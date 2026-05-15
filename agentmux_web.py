from __future__ import annotations

import hashlib
import json
import os
import pty
import select
import socket
import sqlite3
import struct
import subprocess
import sys
import termios
import threading
import webbrowser
import fcntl
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse


def websocket_accept_value(key: str) -> str:
    magic = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"
    digest = hashlib.sha1((key + magic).encode("utf-8")).digest()
    return __import__("base64").b64encode(digest).decode("ascii")


class WebSocketConnection:
    def __init__(self, sock: socket.socket):
        self.sock = sock
        self.sock.settimeout(None)
        self._write_lock = threading.Lock()
        self.closed = False

    def recv_exact(self, size: int) -> bytes:
        chunks = bytearray()
        while len(chunks) < size:
            chunk = self.sock.recv(size - len(chunks))
            if not chunk:
                raise ConnectionError("WebSocket client disconnected")
            chunks.extend(chunk)
        return bytes(chunks)

    def recv_frame(self) -> tuple[int, bytes]:
        header = self.recv_exact(2)
        first, second = header[0], header[1]
        opcode = first & 0x0F
        masked = bool(second & 0x80)
        length = second & 0x7F
        if length == 126:
            length = struct.unpack("!H", self.recv_exact(2))[0]
        elif length == 127:
            length = struct.unpack("!Q", self.recv_exact(8))[0]
        mask = self.recv_exact(4) if masked else b""
        payload = self.recv_exact(length) if length else b""
        if masked and payload:
            payload = bytes(byte ^ mask[index % 4] for index, byte in enumerate(payload))
        return opcode, payload

    def send_frame(self, opcode: int, payload: bytes = b"") -> None:
        if self.closed:
            return
        length = len(payload)
        if length < 126:
            header = bytes([0x80 | opcode, length])
        elif length < 65536:
            header = bytes([0x80 | opcode, 126]) + struct.pack("!H", length)
        else:
            header = bytes([0x80 | opcode, 127]) + struct.pack("!Q", length)
        with self._write_lock:
            self.sock.sendall(header + payload)

    def send_text(self, text: str) -> None:
        self.send_frame(0x1, text.encode("utf-8"))

    def send_binary(self, payload: bytes) -> None:
        self.send_frame(0x2, payload)

    def send_json(self, payload: dict[str, object]) -> None:
        self.send_text(json.dumps(payload))

    def send_pong(self, payload: bytes = b"") -> None:
        self.send_frame(0xA, payload)

    def close(self, code: int = 1000, reason: str = "") -> None:
        if self.closed:
            return
        payload = struct.pack("!H", code)
        if reason:
            payload += reason.encode("utf-8")[:120]
        try:
            self.send_frame(0x8, payload)
        except OSError:
            pass
        self.closed = True
        try:
            self.sock.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass
        try:
            self.sock.close()
        except OSError:
            pass


class TmuxAttachBridge:
    def __init__(self, tmux_session: str):
        self.tmux_session = tmux_session
        self.master_fd, slave_fd = pty.openpty()
        env = os.environ.copy()
        env.pop("TMUX", None)
        env.setdefault("TERM", "xterm-256color")
        self.process = subprocess.Popen(
            ["tmux", "attach-session", "-t", tmux_session],
            stdin=slave_fd,
            stdout=slave_fd,
            stderr=slave_fd,
            env=env,
            close_fds=True,
        )
        os.close(slave_fd)
        os.set_blocking(self.master_fd, False)

    def write(self, data: bytes) -> None:
        if not data:
            return
        os.write(self.master_fd, data)

    def resize(self, cols: int, rows: int) -> None:
        cols = max(20, min(400, int(cols)))
        rows = max(5, min(200, int(rows)))
        winsize = struct.pack("HHHH", rows, cols, 0, 0)
        fcntl.ioctl(self.master_fd, termios.TIOCSWINSZ, winsize)

    def wait(self) -> int | None:
        return self.process.poll()

    def terminate(self) -> None:
        if self.process.poll() is None:
            try:
                self.process.terminate()
                self.process.wait(timeout=1.0)
            except (subprocess.TimeoutExpired, ProcessLookupError):
                try:
                    self.process.kill()
                except ProcessLookupError:
                    pass
        try:
            os.close(self.master_fd)
        except OSError:
            pass


def websocket_handshake(handler: BaseHTTPRequestHandler) -> WebSocketConnection:
    if handler.headers.get("Upgrade", "").lower() != "websocket":
        raise SystemExit("WebSocket upgrade required.")
    key = handler.headers.get("Sec-WebSocket-Key", "").strip()
    if not key:
        raise SystemExit("Missing WebSocket key.")
    handler.send_response(HTTPStatus.SWITCHING_PROTOCOLS)
    handler.send_header("Upgrade", "websocket")
    handler.send_header("Connection", "Upgrade")
    handler.send_header("Sec-WebSocket-Accept", websocket_accept_value(key))
    handler.end_headers()
    handler.wfile.flush()
    handler.close_connection = True
    return WebSocketConnection(handler.connection)


def pump_tmux_output(ws: WebSocketConnection, bridge: TmuxAttachBridge, stop_event: threading.Event) -> None:
    process_exited = False
    try:
        while not stop_event.is_set():
            ready, _, _ = select.select([bridge.master_fd], [], [], 0.25)
            if bridge.master_fd not in ready:
                if bridge.wait() is not None:
                    process_exited = True
                    break
                continue
            try:
                chunk = os.read(bridge.master_fd, 65536)
            except BlockingIOError:
                continue
            if not chunk:
                process_exited = bridge.wait() is not None
                break
            ws.send_binary(chunk)
    except (ConnectionError, OSError):
        pass
    finally:
        stop_event.set()
        if process_exited:
            try:
                ws.send_json({"type": "status", "message": "Runtime exited. Falling back to snapshot."})
            except OSError:
                pass
        try:
            ws.close(1000, "tmux-ended" if process_exited else "stream-closed")
        except OSError:
            pass


def serve_terminal_websocket(handler: BaseHTTPRequestHandler, core, session: sqlite3.Row) -> None:
    ws = websocket_handshake(handler)
    if not core.has_tmux_session(session["tmux_session"]):
        ws.send_json({"type": "status", "message": "Runtime stopped. Falling back to snapshot."})
        ws.close(1000, "runtime-stopped")
        return

    bridge = TmuxAttachBridge(session["tmux_session"])
    stop_event = threading.Event()
    output_thread = threading.Thread(target=pump_tmux_output, args=(ws, bridge, stop_event), daemon=True)
    output_thread.start()
    ws.send_json({"type": "status", "message": f"Attached to tmux session {session['tmux_session']}."})
    try:
        while not stop_event.is_set():
            opcode, payload = ws.recv_frame()
            if opcode == 0x8:
                break
            if opcode == 0x9:
                ws.send_pong(payload)
                continue
            if opcode != 0x1:
                continue
            message = json.loads(payload.decode("utf-8")) if payload else {}
            kind = str(message.get("type", ""))
            if kind == "input":
                bridge.write(str(message.get("data", "")).encode("utf-8"))
            elif kind == "resize":
                bridge.resize(int(message.get("cols", 80)), int(message.get("rows", 24)))
            elif kind == "ping":
                ws.send_json({"type": "pong"})
    except (ConnectionError, OSError, json.JSONDecodeError, ValueError):
        pass
    finally:
        stop_event.set()
        bridge.terminate()
        ws.close()


def choose_directory(core) -> dict[str, str] | None:
    script = 'POSIX path of (choose folder with prompt "Choose project folder")'
    result = subprocess.run(["osascript", "-e", script], check=False, capture_output=True, text=True)
    if result.returncode != 0:
        stderr = (result.stderr or "").strip().lower()
        if "user canceled" in stderr or "-128" in stderr:
            return None
        raise SystemExit((result.stderr or "Folder picker failed.").strip())
    workdir = (result.stdout or "").strip()
    if not workdir:
        return None
    resolved = Path(workdir).expanduser().resolve()
    if not resolved.exists() or not resolved.is_dir():
        raise SystemExit("Selected folder is not available.")
    return {"project": core.normalize_project(resolved.name), "workdir": str(resolved)}


def web_command(args, core, web_index_html: str) -> None:
    """Run the local web dashboard.

    The web server lives outside the core CLI module so browser/terminal bridge
    experiments do not make the portable agentmux command surface harder to
    maintain.
    """

    class Handler(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, format: str, *args: object) -> None:
            return

        def send_json(self, payload: object, status: int = HTTPStatus.OK) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
            self.send_header("Pragma", "no-cache")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def send_html(self, body: str) -> None:
            encoded = body.encode("utf-8")
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
            self.send_header("Pragma", "no-cache")
            self.send_header("Content-Length", str(len(encoded)))
            self.end_headers()
            self.wfile.write(encoded)

        def read_json(self) -> dict[str, object]:
            length = int(self.headers.get("Content-Length", "0"))
            if length <= 0:
                return {}
            raw = self.rfile.read(length)
            if not raw:
                return {}
            return json.loads(raw.decode("utf-8"))

        def resolve_path_session(self, path: str) -> tuple[sqlite3.Row, list[str]]:
            parts = [part for part in path.split("/") if part]
            if len(parts) < 3 or parts[0] != "api" or parts[1] != "sessions":
                raise SystemExit("Unknown endpoint")
            with core.db() as conn:
                session = core.resolve_session(conn, parts[2])
            return session, parts[3:]

        def resolve_ws_session(self, path: str) -> sqlite3.Row:
            parts = [part for part in path.split("/") if part]
            if len(parts) != 4 or parts[0] != "ws" or parts[1] != "sessions" or parts[3] != "terminal":
                raise SystemExit("Unknown endpoint")
            with core.db() as conn:
                return core.resolve_session(conn, parts[2])

        def resolve_project_path(self, path: str) -> tuple[str, list[str]]:
            parts = [part for part in path.split("/") if part]
            if len(parts) < 3 or parts[0] != "api" or parts[1] != "projects":
                raise SystemExit("Unknown endpoint")
            return core.normalize_project(parts[2]), parts[3:]

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            if parsed.path.startswith("/ws/sessions/"):
                try:
                    session = self.resolve_ws_session(parsed.path)
                    serve_terminal_websocket(self, core, session)
                except SystemExit as exc:
                    self.send_json({"error": str(exc)}, status=HTTPStatus.NOT_FOUND)
                return
            if parsed.path == "/api/projects/choose-directory":
                try:
                    selection = choose_directory(core)
                    self.send_json({"selection": selection})
                except SystemExit as exc:
                    self.send_json({"error": str(exc)}, status=HTTPStatus.BAD_REQUEST)
                return
            if parsed.path == "/":
                self.send_html(web_index_html)
                return
            if parsed.path == "/api/board":
                with core.db() as conn:
                    sessions = core.sort_sessions_for_attention(core.refresh_all(conn))
                    self.send_json({"projects": core.build_board_projects(sessions)})
                return
            if parsed.path == "/api/sessions":
                with core.db() as conn:
                    sessions = core.sort_sessions_for_attention(core.refresh_all(conn))
                    self.send_json({"sessions": [core.session_summary(session) for session in sessions]})
                return
            if parsed.path.startswith("/api/projects/"):
                try:
                    project_name, extra = self.resolve_project_path(parsed.path)
                    if extra:
                        raise SystemExit("Unknown endpoint")
                    with core.db() as conn:
                        self.send_json(core.project_detail(conn, project_name))
                except SystemExit as exc:
                    self.send_json({"error": str(exc)}, status=HTTPStatus.NOT_FOUND)
                return
            if parsed.path.startswith("/api/sessions/"):
                try:
                    session, extra = self.resolve_path_session(parsed.path)
                    if extra and extra != ["terminal"]:
                        raise SystemExit("Unknown endpoint")
                    with core.db() as conn:
                        resolved = core.resolve_session(conn, session["id"])
                        if extra == ["terminal"]:
                            refreshed = core.refresh_one(conn, resolved)
                            query = parse_qs(parsed.query)
                            try:
                                lines = max(80, min(2000, int(query.get("lines", ["800"])[0])))
                            except ValueError:
                                lines = 800
                            running = core.has_tmux_session(refreshed["tmux_session"])
                            output = core.capture_terminal_pane(refreshed["tmux_session"], lines=lines) if running else refreshed["last_output"]
                            self.send_json({"id": refreshed["id"], "running": running, "output": output or ""})
                        else:
                            self.send_json(core.session_detail(conn, resolved))
                except SystemExit as exc:
                    self.send_json({"error": str(exc)}, status=HTTPStatus.NOT_FOUND)
                return
            self.send_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)

        def do_POST(self) -> None:
            parsed = urlparse(self.path)
            try:
                payload = self.read_json()
                if parsed.path == "/api/projects/import":
                    workdir = str(payload.get("workdir", "")).strip()
                    if not workdir:
                        raise SystemExit("Workdir is required.")
                    resolved_workdir = Path(workdir).expanduser().resolve()
                    if not resolved_workdir.exists() or not resolved_workdir.is_dir():
                        raise SystemExit("Workdir must be an existing directory.")
                    project_name = str(payload.get("project", "")).strip() or resolved_workdir.name
                    harness_id = str(payload.get("harness", "shell")).strip() or "shell"
                    with core.db() as conn:
                        snapshot = core.project_sync_payload(conn, project_name, workdir=str(resolved_workdir), harness_id=harness_id)
                        detail = core.project_detail(conn, snapshot["project"])
                        self.send_json(detail)
                    return
                if parsed.path.startswith("/api/projects/"):
                    project_name, extra = self.resolve_project_path(parsed.path)
                    if extra == ["delete"]:
                        with core.db() as conn:
                            result = core.delete_project_sessions(conn, project_name, force=bool(payload.get("force", True)))
                            sessions = core.sort_sessions_for_attention(core.refresh_all(conn))
                            self.send_json({
                                "ok": True,
                                "deleted_project": result["project"],
                                "deleted_sessions": result["deleted_sessions"],
                                "projects": core.build_board_projects(sessions),
                            })
                        return
                    if len(extra) != 2 or extra[0] != "manager":
                        raise SystemExit("Unknown endpoint")
                    action = extra[1]
                    with core.db() as conn:
                        if action == "ensure":
                            harness_id = str(payload.get("harness", "shell")).strip() or "shell"
                            core.create_project_manager(conn, project_name, harness_id=harness_id)
                        elif action == "send":
                            text = str(payload.get("text", "")).strip()
                            if not text:
                                raise SystemExit("Prompt text is required.")
                            manager = core.create_project_manager(conn, project_name)
                            core.send_text_to_session(conn, manager, text)
                        else:
                            raise SystemExit("Unknown endpoint")
                        self.send_json(core.project_detail(conn, project_name))
                    return
                if not parsed.path.startswith("/api/sessions/"):
                    self.send_json({"error": "Not found"}, status=HTTPStatus.NOT_FOUND)
                    return
                session, extra = self.resolve_path_session(parsed.path)
                if len(extra) != 1:
                    raise SystemExit("Unknown endpoint")
                action = extra[0]
                with core.db() as conn:
                    current = core.resolve_session(conn, session["id"])
                    if action == "send":
                        text = str(payload.get("text", "")).strip()
                        if not text:
                            raise SystemExit("Prompt text is required.")
                        updated = core.send_input_to_runtime(conn, current, text, enter=not bool(payload.get("no_enter", False)))
                    elif action == "input":
                        text = str(payload.get("text", ""))
                        if not core.has_tmux_session(current["tmux_session"]):
                            raise SystemExit("Runtime is not running.")
                        core.send_terminal_input(current["tmux_session"], text)
                        now = core.utc_now()
                        conn.execute(
                            "UPDATE sessions SET last_activity_at = ?, updated_at = ? WHERE id = ?",
                            (now, now, current["id"]),
                        )
                        updated = core.resolve_session(conn, current["id"])
                    elif action == "stop":
                        updated = core.stop_runtime(conn, current)
                    elif action == "kill":
                        updated = core.kill_runtime(conn, current)
                    elif action == "resume":
                        command_override = str(payload.get("cmd", "")).strip() or None
                        prompt = str(payload.get("prompt", "")).strip() or None
                        ready_timeout = float(payload.get("ready_timeout", 25.0))
                        updated = core.resume_session_runtime(conn, current, command_override=command_override, prompt=prompt, ready_timeout=ready_timeout)
                    elif action == "state":
                        new_state = str(payload.get("state", "")).strip()
                        if new_state not in core.AGENT_STATES:
                            raise SystemExit(f"State must be one of: {', '.join(core.AGENT_STATES)}")
                        updated = core.update_manual_agent_state(conn, current, new_state)
                    elif action == "delete":
                        deleted = core.delete_session_record(conn, current, force=bool(payload.get("force", True)))
                        sessions = core.sort_sessions_for_attention(core.refresh_all(conn))
                        self.send_json({
                            "ok": True,
                            "deleted_session": deleted,
                            "projects": core.build_board_projects(sessions),
                        })
                        return
                    else:
                        raise SystemExit("Unknown action")
                    self.send_json(core.session_detail(conn, updated))
            except SystemExit as exc:
                self.send_json({"error": str(exc)}, status=HTTPStatus.BAD_REQUEST)
            except json.JSONDecodeError:
                self.send_json({"error": "Invalid JSON body."}, status=HTTPStatus.BAD_REQUEST)

    try:
        server = ThreadingHTTPServer((args.host, args.port), Handler)
    except OSError as exc:
        if exc.errno == 48:
            host = args.host if args.host not in {"0.0.0.0", "::"} else "127.0.0.1"
            print(
                f"Port {args.port} is already in use. Open http://{host}:{args.port} if the dashboard is already running, "
                f"or run `./agentmux web --port {args.port + 1}`.",
                file=sys.stderr,
            )
            raise SystemExit(1) from exc
        raise
    host = args.host if args.host not in {"0.0.0.0", "::"} else "127.0.0.1"
    url = f"http://{host}:{args.port}"
    print(f"agentmux web running at {url}")
    if args.open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
