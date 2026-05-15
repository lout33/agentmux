---
name: agentmux
description: Use when working with agentmux, tmux-backed agent supervision, project managers, project workers, the local agentmux web UI, or durable terminal agent runtimes. Trigger on requests like create a worker, start a manager, supervise agents, attach to a worker, send input to an agent, import a tmux session, open the dashboard, or coordinate terminal agents in one repo.
---

# agentmux

Use `agentmux` as the supervision layer over `tmux`.

Core model:

- `tmux` keeps runtimes alive
- `agentmux` tracks durable agent identities, state, logs, and events
- prefer `agentmux` commands over raw `tmux` when the runtime should stay supervised

Default behavior:

- prefer `shell` harness for project managers and project workers unless the user explicitly wants `opencode`, `claude`, `codex`, `pi`, or `custom`
- use `opencode` harness only when the user specifically wants an OpenCode runtime inside the managed session
- if the user wants a plain terminal they can later attach to, use `shell`

Main commands:

```bash
agentmux ls
agentmux show <agent>
agentmux logs <agent>
agentmux attach <agent>
agentmux send <agent> "<text>"
agentmux stop <agent>
agentmux kill <agent>
agentmux resume <agent>
agentmux delete <agent> --force
agentmux events --session <agent>
agentmux watch
agentmux console
agentmux web --open
```

Project workflows:

- create a manager for a repo or lane:

```bash
agentmux project-sync <project> --workdir <repo-path> --harness shell
```

- create a project worker:

```bash
agentmux worker <project> <agent-name> --workdir <repo-path> --harness shell
```

- scope supervision to one project:

```bash
agentmux ls --project <project>
agentmux watch --project <project>
agentmux console --project <project>
agentmux events --project <project>
```

Import workflow:

- if a runtime already exists in tmux, adopt it instead of recreating it
- discover untracked sessions first:

```bash
agentmux discover
```

- import an existing session:

```bash
agentmux import --agent <name> --tmux-session <tmux-session> --harness <harness>
```

- for imported OpenCode sessions, include the native session id when known:

```bash
agentmux import --agent <name> --tmux-session <tmux-session> --harness opencode --session-id <ses_id>
```

Operator guidance:

- use `agentmux console` for terminal-first supervision with selection, logs, and prompt sending
- use `agentmux web --open` for browser-based project boards and per-project general-agent control
- use `agentmux attach <agent>` when the user wants direct terminal control of a runtime
- use `agentmux send <agent> "..."` for one-shot steering without attaching
- use `agentmux logs <agent>` or `agentmux show <agent>` before making assumptions about runtime state

Important details:

- local state lives in `.agentmux/agentmux.db`
- project manager and worker flows now default to `shell`; do not switch them to `opencode` unless requested
- `agentmux` runtime state is heuristic, so verify with `show`, `logs`, `attach`, or `watch` when status is unclear
- if `tmux` is missing, `agentmux` cannot operate

Examples:

```bash
agentmux project-sync agentmux --workdir /absolute/path/to/agentmux --harness shell
agentmux worker agentmux researcher --workdir /absolute/path/to/agentmux --harness shell
agentmux send researcher "inspect the failing route and report back"
agentmux attach researcher
agentmux web --open
```
