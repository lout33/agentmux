from __future__ import annotations


WEB_INDEX_HTML = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>agentmux</title>
  <style>
    :root {
      color-scheme: dark;
      --bg: #070c16;
      --surface: #0e1624;
      --surface-2: #111b2b;
      --surface-3: #162235;
      --surface-4: #1b2a42;
      --line: #21304c;
      --line-soft: #182338;
      --text: #edf2ff;
      --text-2: #bfd0ee;
      --muted: #7e91b2;
      --dim: #51627f;
      --accent: #6aa6ff;
      --accent-dim: rgba(106, 166, 255, 0.14);
      --accent-border: rgba(106, 166, 255, 0.34);
      --green: #2fd783;
      --green-dim: rgba(47, 215, 131, 0.12);
      --green-border: rgba(47, 215, 131, 0.28);
      --yellow: #efbb4a;
      --yellow-dim: rgba(239, 187, 74, 0.12);
      --yellow-border: rgba(239, 187, 74, 0.28);
      --red: #f66b76;
      --red-dim: rgba(246, 107, 118, 0.12);
      --red-border: rgba(246, 107, 118, 0.28);
      --purple: #b38fff;
      --purple-dim: rgba(179, 143, 255, 0.12);
      --purple-border: rgba(179, 143, 255, 0.28);
      --blue: #61c1ff;
      --blue-dim: rgba(97, 193, 255, 0.12);
      --blue-border: rgba(97, 193, 255, 0.28);
      --shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
      --radius: 12px;
      --radius-lg: 18px;
    }
    * { box-sizing: border-box; margin: 0; }
    body {
      min-height: 100dvh;
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", sans-serif;
      background:
        radial-gradient(circle at top, rgba(31, 52, 92, 0.35), transparent 36%),
        var(--bg);
      color: var(--text);
      overflow: hidden;
      -webkit-font-smoothing: antialiased;
    }
    button, input, select, textarea { font: inherit; }
    button { color: inherit; }
    .mono { font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
    .app {
      display: grid;
      grid-template-columns: 272px minmax(0, 1fr);
      height: 100dvh;
    }
    .sidebar {
      border-right: 1px solid var(--line);
      background: rgba(8, 13, 22, 0.96);
      display: flex;
      flex-direction: column;
      min-height: 0;
    }
    .sidebar-head {
      padding: 18px 18px 14px;
      border-bottom: 1px solid var(--line-soft);
      display: flex;
      flex-direction: column;
      gap: 12px;
      flex-shrink: 0;
    }
    .logo {
      font-size: 16px;
      font-weight: 800;
      letter-spacing: -0.03em;
    }
    .logo span { color: var(--accent); }
    .sidebar-label {
      font-size: 10px;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--dim);
      font-weight: 700;
    }
    .search-wrap {
      position: relative;
    }
    .search-wrap svg {
      position: absolute;
      left: 11px;
      top: 50%;
      transform: translateY(-50%);
      width: 14px;
      height: 14px;
      color: var(--dim);
    }
    .search {
      width: 100%;
      background: var(--surface);
      border: 1px solid var(--line);
      border-radius: 10px;
      padding: 9px 12px 9px 33px;
      color: var(--text);
      font-size: 13px;
      outline: none;
    }
    .search:focus { border-color: var(--accent-border); }
    .stats {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }
    .stat-chip, .filter-chip, .node-badge, .summary-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 8px;
      border-radius: 999px;
      border: 1px solid var(--line);
      background: var(--surface);
      font-size: 11px;
      color: var(--text-2);
      white-space: nowrap;
    }
    .dot {
      width: 6px;
      height: 6px;
      border-radius: 50%;
      flex-shrink: 0;
    }
    .dot.green { background: var(--green); }
    .dot.yellow { background: var(--yellow); }
    .dot.blue { background: var(--blue); }
    .filters {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
    }
    .import-card {
      display: flex;
      flex-direction: column;
      gap: 8px;
      padding: 10px;
      border: 1px solid var(--line);
      border-radius: 12px;
      background: var(--surface);
    }
    .import-input {
      width: 100%;
      background: var(--surface-2);
      border: 1px solid var(--line);
      border-radius: 10px;
      padding: 9px 10px;
      color: var(--text);
      font-size: 12px;
      outline: none;
    }
    .import-input:focus {
      border-color: var(--accent-border);
    }
    .import-row {
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto auto;
      gap: 8px;
      align-items: center;
    }
    .import-hint {
      color: var(--dim);
      font-size: 11px;
      line-height: 1.45;
    }
    .filter-chip {
      cursor: pointer;
      background: transparent;
      color: var(--muted);
      transition: all 0.14s ease;
    }
    .filter-chip:hover {
      background: var(--surface-2);
      color: var(--text);
    }
    .filter-chip.active {
      background: var(--accent-dim);
      border-color: var(--accent-border);
      color: var(--accent);
    }
    .project-list {
      padding: 12px 10px 18px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 8px;
      min-height: 0;
    }
    .project-item {
      width: 100%;
      border: 1px solid var(--line-soft);
      border-radius: 14px;
      background: transparent;
      text-align: left;
      padding: 12px;
      cursor: pointer;
      transition: all 0.14s ease;
    }
    .project-item:hover {
      background: var(--surface-2);
      border-color: var(--line);
    }
    .project-item.active {
      background: linear-gradient(180deg, rgba(22, 34, 53, 0.96), rgba(13, 22, 37, 0.96));
      border-color: var(--accent-border);
      box-shadow: inset 0 0 0 1px rgba(106, 166, 255, 0.12);
    }
    .project-row {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 10px;
    }
    .project-title {
      font-size: 14px;
      font-weight: 700;
      color: var(--text);
      line-height: 1.2;
    }
    .project-sub {
      font-size: 11px;
      color: var(--muted);
      margin-top: 5px;
      line-height: 1.45;
    }
    .project-counts {
      display: flex;
      flex-wrap: wrap;
      gap: 4px;
      margin-top: 10px;
    }
    .count-pill {
      padding: 3px 7px;
      border-radius: 999px;
      font-size: 10px;
      border: 1px solid var(--line);
      color: var(--muted);
      background: var(--surface);
    }
    .count-pill.review { color: var(--yellow); border-color: var(--yellow-border); background: var(--yellow-dim); }
    .count-pill.in_progress { color: var(--blue); border-color: var(--blue-border); background: var(--blue-dim); }
    .count-pill.done { color: var(--green); border-color: var(--green-border); background: var(--green-dim); }
    .count-pill.todo { color: var(--dim); }
    .workspace {
      min-height: 0;
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }
    .workspace-bar {
      padding: 18px 22px 14px;
      border-bottom: 1px solid var(--line-soft);
      background: rgba(8, 13, 22, 0.75);
      backdrop-filter: blur(12px);
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      flex-shrink: 0;
    }
    .workspace-kicker {
      font-size: 10px;
      text-transform: uppercase;
      letter-spacing: 0.12em;
      color: var(--dim);
      font-weight: 800;
      margin-bottom: 6px;
    }
    .workspace-title {
      font-size: 24px;
      font-weight: 800;
      letter-spacing: -0.03em;
      line-height: 1.05;
    }
    .workspace-sub {
      font-size: 12px;
      color: var(--muted);
      margin-top: 6px;
      max-width: 70ch;
      line-height: 1.5;
    }
    .workspace-meta {
      display: flex;
      flex-wrap: wrap;
      justify-content: flex-end;
      gap: 6px;
      max-width: 420px;
    }
    .canvas-wrap {
      min-height: 0;
      overflow: auto;
      padding: 24px 28px 34px;
      position: relative;
      background:
        linear-gradient(rgba(255, 255, 255, 0.018) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255, 255, 255, 0.018) 1px, transparent 1px),
        linear-gradient(180deg, rgba(9, 14, 24, 0.94), rgba(7, 12, 22, 0.98));
      background-size: 100% 28px, 28px 100%, 100% 100%;
    }
    .canvas-empty {
      min-height: 100%;
      border: 1px dashed var(--line);
      border-radius: 22px;
      display: flex;
      align-items: center;
      justify-content: center;
      color: var(--dim);
      font-size: 14px;
      text-align: center;
      padding: 32px;
      background: rgba(14, 22, 36, 0.35);
    }
    .warroom {
      min-width: 840px;
      display: flex;
      flex-direction: column;
      gap: 18px;
    }
    .manager-node,
    .agent-node {
      border: 1px solid var(--line);
      background: linear-gradient(180deg, rgba(17, 27, 43, 0.96), rgba(12, 19, 31, 0.96));
      border-radius: var(--radius-lg);
      color: inherit;
      box-shadow: var(--shadow);
    }
    .manager-node,
    .agent-node {
      width: 100%;
      text-align: left;
      padding: 12px 13px;
      cursor: pointer;
      transition: border-color 0.14s ease, transform 0.14s ease, background 0.14s ease;
    }
    .manager-node:hover,
    .agent-node:hover {
      border-color: var(--accent-border);
      transform: translateY(-1px);
    }
    .manager-node.active,
    .agent-node.active {
      border-color: var(--accent-border);
      box-shadow: inset 0 0 0 1px rgba(106, 166, 255, 0.12), var(--shadow);
      background: linear-gradient(180deg, rgba(21, 34, 54, 0.98), rgba(13, 22, 36, 0.98));
    }
    .node-kicker {
      font-size: 10px;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: var(--dim);
      font-weight: 700;
      margin-bottom: 6px;
    }
    .node-title {
      font-size: 16px;
      font-weight: 800;
      letter-spacing: -0.02em;
      line-height: 1.1;
      color: var(--text);
    }
    .node-sub {
      margin-top: 6px;
      font-size: 12px;
      color: var(--muted);
      line-height: 1.5;
    }
    .node-metrics {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 10px;
    }
    .branch-grid {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 18px;
      align-items: start;
    }
    .branch {
      display: flex;
      flex-direction: column;
      gap: 10px;
      min-width: 0;
    }
    .agent-node {
      width: 100%;
      text-align: left;
      padding: 12px 13px;
      cursor: pointer;
      transition: border-color 0.14s ease, transform 0.14s ease;
    }
    .agent-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
    }
    .agent-name {
      font-size: 13px;
      font-weight: 700;
      line-height: 1.25;
      color: var(--text);
    }
    .agent-meta {
      margin-top: 6px;
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      font-size: 11px;
      color: var(--muted);
    }
    .agent-preview {
      margin-top: 8px;
      font-size: 11px;
      line-height: 1.45;
      color: var(--text-2);
      opacity: 0.82;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
      word-break: break-word;
    }
    .node-badges {
      display: flex;
      gap: 4px;
      flex-wrap: wrap;
      justify-content: flex-end;
      flex-shrink: 0;
    }
    .node-badge { font-size: 10px; font-weight: 700; }
    .runtime-running { color: var(--green); border-color: var(--green-border); background: var(--green-dim); }
    .runtime-starting { color: var(--blue); border-color: var(--blue-border); background: var(--blue-dim); }
    .runtime-waiting { color: var(--yellow); border-color: var(--yellow-border); background: var(--yellow-dim); }
    .runtime-idle { color: var(--purple); border-color: var(--purple-border); background: var(--purple-dim); }
    .runtime-stopped { color: var(--red); border-color: var(--red-border); background: var(--red-dim); }
    .attention-stale { color: var(--purple); border-color: var(--purple-border); background: var(--purple-dim); }
    .attention-waiting { color: var(--yellow); border-color: var(--yellow-border); background: var(--yellow-dim); }
    .attention-failed { color: var(--red); border-color: var(--red-border); background: var(--red-dim); }
    .attention-done { color: var(--green); border-color: var(--green-border); background: var(--green-dim); }
    .summary-pill {
      border-radius: 10px;
      padding: 8px 10px;
      background: rgba(10, 15, 25, 0.82);
      border-color: var(--line-soft);
      font-size: 12px;
    }
    .summary-pill strong {
      color: var(--text);
      font-size: 13px;
    }
    .detail-shell {
      min-width: 0;
      overflow: hidden;
      border-left: 1px solid transparent;
      background: var(--bg);
    }
    .app.detail-open .detail-shell {
      border-left-color: var(--line);
    }
    .detail-empty {
      display: flex;
      align-items: center;
      justify-content: center;
      height: 100%;
      color: var(--dim);
      text-align: center;
      padding: 28px;
      font-size: 13px;
      line-height: 1.6;
    }
    .detail {
      display: flex;
      flex-direction: column;
      min-height: 100%;
      overflow: hidden;
    }

    /* ── Focus Panel Header (mirrors ai_terminal panel.panel-focus) ── */
    .detail-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 10px 14px;
      border-bottom: 1px solid var(--line);
      background: var(--bg-2);
      flex-shrink: 0;
    }
    .detail-header-body {
      display: flex;
      flex-direction: column;
      gap: 6px;
      padding: 8px 14px 10px;
      background: var(--bg-2, #111113);
      border-bottom: 1px solid var(--line);
    }
    .detail-meta-compact {
      display: flex;
      flex-wrap: wrap;
      gap: 4px 10px;
      font-size: 11px;
      color: var(--text-3, #71717a);
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    }
    .detail-meta-compact span {
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      max-width: 220px;
    }
    .detail-head-row {
      display: flex;
      justify-content: space-between;
      gap: 8px;
      align-items: center;
    }
    .detail-head-main {
      min-width: 0;
    }
    .detail-name {
      font-size: 12.5px;
      font-weight: 600;
      margin-top: 2px;
      letter-spacing: -0.01em;
      line-height: 1.2;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .panel-kicker {
      font-size: 9.5px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--text-3);
    }
    .panel-subtitle {
      margin-top: 3px;
      font-size: 11px;
      color: var(--text-3);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .focus-header-actions {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-shrink: 0;
    }
    .worker-action {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      border: none;
      border-radius: var(--radius-sm, 4px);
      background: var(--panel-2, #1c1c21);
      color: var(--text-3, #71717a);
      padding: 3px 8px;
      font-size: 10px;
      font-weight: 600;
      cursor: pointer;
      transition: all 150ms ease;
    }
    .worker-action:hover {
      background: var(--panel-hover, #222228);
      color: var(--text, #fafafa);
    }
    .worker-action.is-danger:hover {
      background: var(--red-dim, rgba(248,113,113,0.12));
      color: var(--red, #f87171);
    }
    .detail-close {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      border: none;
      border-radius: var(--radius-sm, 4px);
      background: var(--panel-2, #1c1c21);
      color: var(--text-3, #71717a);
      padding: 3px 8px;
      font-size: 10px;
      font-weight: 600;
      cursor: pointer;
      transition: all 150ms ease;
    }
    .detail-close:hover {
      background: var(--panel-hover, #222228);
      color: var(--text, #fafafa);
    }
    .panel-badge {
      display: inline-flex;
      align-items: center;
      padding: 3px 9px;
      border-radius: 99px;
      font-size: 9.5px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.06em;
    }
    .badge-muted,
    .panel-badge.state-idle,
    .panel-badge.state-stopped {
      background: var(--panel-2, #1c1c21);
      color: var(--text-3, #71717a);
    }
    .panel-badge.state-running {
      background: var(--green-dim, rgba(52,211,153,0.12));
      color: var(--green, #34d399);
    }
    .panel-badge.state-starting,
    .panel-badge.state-active,
    .panel-badge.state-in_progress {
      background: var(--accent-dim, rgba(109,158,255,0.15));
      color: var(--accent, #6d9eff);
    }
    .panel-badge.state-waiting,
    .panel-badge.state-review {
      background: var(--yellow-dim, rgba(234,179,8,0.12));
      color: var(--yellow, #eab308);
    }
    .panel-badge.state-failed {
      background: var(--red-dim, rgba(248,113,113,0.12));
      color: var(--red, #f87171);
    }
    .panel-badge.state-finished,
    .panel-badge.state-done {
      background: var(--panel-2, #1c1c21);
      color: var(--text-3, #71717a);
    }
    .detail-inline-meta {
      display: flex;
      flex-wrap: wrap;
      gap: 4px 10px;
      color: var(--text-3, #71717a);
      font-size: 11px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    }
    .detail-inline-meta span {
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      max-width: 220px;
    }

    /* ── Meta Cards ── */
    .detail-meta {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 4px;
    }
    .detail-meta-item {
      padding: 5px 8px;
      border-radius: 4px;
      border: 1px solid var(--line);
      background: var(--bg, #09090b);
    }
    .meta-label {
      font-size: 8.5px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--text-3, #71717a);
      font-weight: 600;
    }
    .meta-value {
      margin-top: 1px;
      color: var(--text-2, #a1a1aa);
      font-size: 10.5px;
      line-height: 1.35;
      word-break: break-word;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    }

    /* ── Controls Bar ── */
    .detail-controls {
      padding: 10px 14px;
      border-bottom: 1px solid var(--line);
      flex-shrink: 0;
      background: var(--bg-2, #111113);
    }
    .control-label {
      font-size: 9.5px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--text-3, #71717a);
      font-weight: 600;
      margin-bottom: 6px;
    }
    .actions {
      display: flex;
      gap: 4px;
      flex-wrap: wrap;
      align-items: center;
    }
    .btn, .btn-send, .state-select {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      border: none;
      border-radius: var(--radius-sm, 4px);
      font-weight: 600;
      transition: all 150ms ease;
      cursor: pointer;
    }
    .btn {
      background: var(--panel-2, #1c1c21);
      color: var(--text-3, #71717a);
      padding: 3px 8px;
      font-size: 10px;
    }
    .btn:hover {
      background: var(--panel-hover, #222228);
      color: var(--text, #fafafa);
    }
    .btn-accent, .btn-send {
      background: var(--accent-dim, rgba(109,158,255,0.15));
      color: var(--accent, #6d9eff);
      padding: 3px 8px;
      font-size: 10px;
    }
    .btn-accent:hover, .btn-send:hover {
      background: var(--accent, #6d9eff);
      color: #000;
    }
    .btn-danger {
      background: var(--panel-2, #1c1c21);
      color: var(--red, #f87171);
      padding: 3px 8px;
      font-size: 10px;
    }
    .btn-danger:hover { background: var(--red-dim, rgba(248,113,113,0.12)); }
    .state-select {
      background: var(--panel-2, #1c1c21);
      color: var(--text-2, #a1a1aa);
      border: 1px solid var(--line);
      padding: 3px 8px;
      font-size: 10px;
      outline: none;
      border-radius: var(--radius-sm, 4px);
    }
    .state-select:focus {
      border-color: var(--accent, #6d9eff);
    }

    /* ── Chat Stream (terminal-like) ── */
    .chat-stream {
      flex: 1;
      min-height: 0;
      overflow-y: auto;
      padding: 14px;
      display: flex;
      flex-direction: column;
      gap: 8px;
      background: var(--bg, #09090b);
    }
    .chat-empty {
      color: var(--text-3, #71717a);
      font-size: 12px;
      line-height: 1.6;
      text-align: center;
      padding: 28px 16px;
    }
    .terminal-shell {
      flex: 1;
      min-height: 0;
      overflow: hidden;
      background: var(--bg, #09090b);
      display: flex;
      flex-direction: column;
    }
    .terminal-surface {
      flex: 1;
      min-height: 0;
      overflow: auto;
      padding: 10px 12px;
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace;
      font-size: 12px;
      line-height: 1.42;
      color: var(--text-2, #a1a1aa);
      white-space: pre-wrap;
      word-break: break-word;
      background:
        linear-gradient(rgba(255,255,255,0.018) 1px, transparent 1px),
        var(--bg, #09090b);
      background-size: 100% 24px;
    }
    .terminal-surface.interactive {
      padding: 0;
      white-space: normal;
      word-break: normal;
      background: var(--bg, #09090b);
    }
    .terminal-surface.interactive .xterm,
    .terminal-surface.interactive .xterm-viewport,
    .terminal-surface.interactive .xterm-screen {
      height: 100%;
    }
    .terminal-input-row {
      display: grid;
      grid-template-columns: auto minmax(0, 1fr);
      align-items: center;
      gap: 8px;
      padding: 8px 12px;
      border-top: 1px solid var(--line);
      background: var(--bg-2, #111113);
      flex-shrink: 0;
    }
    .terminal-prompt {
      color: var(--green, #34d399);
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 12px;
      user-select: none;
    }
    .terminal-input {
      width: 100%;
      border: 0;
      outline: none;
      background: transparent;
      color: var(--text, #fafafa);
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 12px;
      line-height: 1.4;
    }
    .terminal-status {
      padding: 8px 12px;
      border-top: 1px solid var(--line);
      color: var(--text-3, #71717a);
      font-size: 11px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      background: var(--bg-2, #111113);
    }
    .message {
      display: grid;
      grid-template-columns: 52px minmax(0, 1fr);
      gap: 8px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    }
    .message-meta {
      font-size: 11px;
      color: var(--dim);
      font-weight: 700;
      text-transform: uppercase;
      padding-top: 4px;
    }
    .message.user .message-meta { color: var(--green, #34d399); }
    .message.assistant .message-meta { color: var(--accent, #6d9eff); }
    .message.system .message-meta { color: var(--yellow, #eab308); }
    .message-bubble {
      background: var(--bg-2, #111113);
      border: 1px solid var(--line);
      border-radius: 6px;
      padding: 10px 11px;
      color: var(--text-2, #a1a1aa);
      font-size: 12px;
      line-height: 1.55;
      white-space: pre-wrap;
      word-break: break-word;
    }
    .message.user .message-bubble { color: var(--text, #fafafa); }
    .message.system .message-bubble {
      color: var(--text-3, #71717a);
      font-size: 11px;
    }
    .message-bubble.live::after {
      content: '\u25CC';
      color: var(--accent, #6d9eff);
      margin-left: 3px;
      animation: cursor-blink 1s steps(2, start) infinite;
    }
    @keyframes cursor-blink { 50% { opacity: 0; } }

    /* ── Composer (terminal input) ── */
    .composer-bar {
      padding: 10px 14px 12px;
      border-top: 1px solid var(--line);
      background: var(--bg-2, #111113);
      flex-shrink: 0;
    }
    .prompt-area {
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto;
      gap: 6px;
      align-items: end;
    }
    .composer-wrap {
      display: grid;
      grid-template-columns: auto minmax(0, 1fr);
      gap: 6px;
      align-items: start;
      border: 1px solid var(--line-strong, rgba(255,255,255,0.12));
      border-radius: 6px;
      background: var(--bg, #09090b);
      padding: 7px 10px;
    }
    .composer-wrap:focus-within {
      border-color: var(--accent, #6d9eff);
    }
    .composer-prompt {
      color: var(--green, #34d399);
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 12px;
      user-select: none;
      padding-top: 2px;
    }
    textarea {
      width: 100%;
      min-height: 48px;
      max-height: 180px;
      resize: vertical;
      border: 0;
      background: transparent;
      color: var(--text, #fafafa);
      outline: none;
      font-size: 12px;
      line-height: 1.5;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    }
    .sidebar {
      display: flex;
      flex-direction: column;
      gap: 0;
      background: #111113;
      border-right: 1px solid rgba(255, 255, 255, 0.06);
      overflow: hidden;
    }
    .sidebar-brand {
      padding: 20px 16px 16px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    }
    .sidebar-brand h1 {
      font-size: 15px;
      font-weight: 600;
      letter-spacing: -0.01em;
      color: var(--text);
      display: flex;
      align-items: center;
      gap: 8px;
    }
    .brand-icon {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      width: 22px;
      height: 22px;
      border-radius: 5px;
      background: var(--accent);
      color: #000;
      font-size: 11px;
      font-weight: 700;
    }
    .sidebar-brand p {
      font-size: 11.5px;
      color: var(--dim);
      margin-top: 4px;
      line-height: 1.4;
    }
    .sidebar-head {
      padding: 12px 12px 10px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
      display: flex;
      flex-direction: column;
      gap: 12px;
      flex-shrink: 0;
    }
    .sidebar-section {
      padding: 12px 0;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
    }
    .sidebar-fill-section {
      display: flex;
      flex-direction: column;
      min-height: 0;
    }
    .sessions-section {
      flex: 1;
      border-bottom: 0;
    }
    .section-label {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 0 16px 8px;
      font-size: 10.5px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--dim);
    }
    .count-badge {
      background: rgba(255, 255, 255, 0.06);
      padding: 1px 7px;
      border-radius: 99px;
      font-size: 10px;
      font-weight: 600;
      color: var(--muted);
    }
    .project-list,
    .session-list {
      padding: 0 8px 8px;
      display: flex;
      flex-direction: column;
      gap: 2px;
      overflow-y: auto;
      overflow-x: hidden;
      min-height: 0;
    }
    .project-item,
    .session-item {
      width: 100%;
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto;
      align-items: center;
      gap: 8px;
      padding: 8px 10px;
      border: none;
      border-radius: 8px;
      background: transparent;
      color: var(--text);
      text-align: left;
      cursor: pointer;
      transition: background 0.15s ease;
    }
    .project-item:hover,
    .session-item:hover {
      background: rgba(255, 255, 255, 0.06);
    }
    .project-item.active,
    .session-item.active {
      background: var(--accent-dim);
    }
    .project-item-info,
    .session-item-info {
      min-width: 0;
    }
    .project-title,
    .session-name {
      font-weight: 600;
      font-size: 12.5px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .project-sub,
    .session-subtitle {
      color: var(--dim);
      font-size: 10.5px;
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      margin-top: 1px;
      line-height: 1.4;
    }
    .workspace {
      display: grid;
      grid-template-rows: auto minmax(0, 1fr);
      min-width: 0;
      overflow: hidden;
    }
    .workspace-bar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding: 12px 16px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
      background: #111113;
    }
    .workspace-title {
      font-size: 14px;
      font-weight: 600;
      letter-spacing: -0.01em;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .workspace-sub {
      margin-top: 3px;
      font-size: 11px;
      color: var(--dim);
      max-width: none;
    }
    .workspace-meta {
      display: flex;
      flex-wrap: wrap;
      justify-content: flex-end;
      gap: 6px;
      max-width: 460px;
    }
    .control-room-grid {
      min-height: 0;
      display: grid;
      grid-template-columns: minmax(320px, 0.8fr) minmax(520px, 1.2fr);
      gap: 1px;
      background: rgba(255, 255, 255, 0.06);
    }
    .panel {
      min-height: 0;
      display: flex;
      flex-direction: column;
      background: var(--bg);
      overflow: hidden;
    }
    .panel-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 10px 14px;
      border-bottom: 1px solid rgba(255, 255, 255, 0.06);
      background: #111113;
    }
    .panel-header-left {
      min-width: 0;
    }
    .panel-kicker {
      font-size: 9.5px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--dim);
    }
    .panel-header h2 {
      font-size: 12.5px;
      font-weight: 600;
      margin-top: 2px;
      letter-spacing: -0.01em;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }
    .panel-badge {
      display: inline-flex;
      align-items: center;
      padding: 3px 9px;
      border-radius: 99px;
      font-size: 9.5px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      border: 1px solid var(--line);
      background: var(--surface);
      color: var(--muted);
    }
    .tree-canvas {
      min-height: 0;
      flex: 1;
      overflow: auto;
      padding: 22px 18px 28px;
      background: radial-gradient(circle at top center, rgba(106, 166, 255, 0.08), transparent 30%), var(--bg);
    }
    .tree-root {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 18px;
      min-width: max-content;
    }
    .tree-manager-stack {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
    }
    .tree-branch-line {
      width: 1px;
      height: 28px;
      background: linear-gradient(180deg, rgba(106, 166, 255, 0.55), rgba(106, 166, 255, 0.1));
    }
    .tree-children {
      display: flex;
      align-items: flex-start;
      justify-content: center;
      gap: 16px;
      flex-wrap: wrap;
      position: relative;
      padding-top: 18px;
    }
    .tree-children::before {
      content: '';
      position: absolute;
      top: 0;
      left: 20px;
      right: 20px;
      height: 1px;
      background: rgba(106, 166, 255, 0.18);
    }
    .tree-child-wrap {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
    }
    .tree-child-wrap::before {
      content: '';
      width: 1px;
      height: 18px;
      background: rgba(106, 166, 255, 0.18);
      margin-top: -18px;
    }
    .tree-node {
      min-width: 220px;
      max-width: 280px;
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: 12px;
      background: linear-gradient(180deg, rgba(28, 28, 33, 0.98), rgba(17, 17, 19, 0.98));
      color: var(--text);
      text-align: left;
      padding: 12px;
      cursor: pointer;
      transition: transform 0.15s ease, border-color 0.15s ease, background 0.15s ease;
      box-shadow: none;
    }
    .tree-node:hover {
      transform: translateY(-1px);
      border-color: rgba(106, 166, 255, 0.35);
    }
    .tree-node.active {
      border-color: rgba(106, 166, 255, 0.52);
      box-shadow: inset 0 0 0 1px rgba(106, 166, 255, 0.15);
    }
    .tree-node.is-manager {
      min-width: 260px;
    }
    .agent-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
    }
    .agent-name {
      font-size: 13px;
      font-weight: 600;
      line-height: 1.25;
      color: var(--text);
    }
    .node-kicker,
    .node-sub,
    .agent-meta,
    .agent-preview {
      color: var(--dim);
    }
    .node-sub,
    .agent-meta,
    .agent-preview {
      font-size: 10.5px;
    }
    .tree-empty {
      min-height: 220px;
      display: grid;
      place-items: center;
      color: var(--dim);
      text-align: center;
      font-size: 12px;
      line-height: 1.6;
      padding: 0 16px;
    }
    .detail-shell {
      min-width: 0;
      display: flex;
      flex-direction: column;
      background: var(--bg);
      border-left: 0;
    }
    .detail-empty {
      display: grid;
      place-items: center;
      height: 100%;
      color: var(--dim);
      text-align: center;
      padding: 28px;
      font-size: 12px;
      line-height: 1.6;
    }
    @media (max-width: 1460px) {
      .control-room-grid {
        grid-template-columns: minmax(280px, 0.8fr) minmax(420px, 1.2fr);
      }
    }
    @media (max-width: 1180px) {
      .app {
        grid-template-columns: 1fr;
        height: auto;
        min-height: 100dvh;
      }
      .sidebar {
        border-right: 0;
        border-bottom: 1px solid var(--line);
      }
      .workspace {
        min-height: 60vh;
      }
      .control-room-grid {
        grid-template-columns: 1fr;
      }
      .detail-shell {
        min-height: 55vh;
      }
    }
    @media (max-width: 760px) {
      .workspace-bar,
      .sidebar-head,
      .sidebar-brand {
        padding-left: 14px;
        padding-right: 14px;
      }
      .project-list,
      .session-list,
      .tree-canvas,
      .detail-header,
      .detail-header-body,
      .chat-stream,
      .composer-bar {
        padding-left: 14px;
        padding-right: 14px;
      }
      .detail-meta,
      .prompt-area {
        grid-template-columns: 1fr;
      }
      .workspace-meta {
        justify-content: flex-start;
      }
    }
  </style>
</head>
<body>
  <div class="app" id="app-shell">
    <aside class="sidebar">
      <div class="sidebar-brand">
        <h1><span class="brand-icon">AI</span> agentmux</h1>
        <p>Control room for project generals, workers, and live local sessions.</p>
      </div>
      <div class="sidebar-head">
        <div>
          <div class="sidebar-label">Search</div>
          <div class="search-wrap">
            <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
            <input id="search" class="search" type="search" placeholder="Search agents, projects, paths">
          </div>
        </div>
        <div>
          <div class="sidebar-label">Live state</div>
          <div id="stats" class="stats"></div>
        </div>
        <div>
          <div class="sidebar-label">Focus</div>
          <div id="filters" class="filters"></div>
        </div>
        <form id="import-form" class="import-card">
          <div class="sidebar-label">Import Project</div>
          <input id="import-workdir" class="import-input mono" type="text" placeholder="/absolute/path/to/project" autocomplete="off" spellcheck="false">
          <div class="import-row">
            <input id="import-project" class="import-input" type="text" placeholder="project name (optional)" autocomplete="off" spellcheck="false">
            <button id="choose-folder" class="btn" type="button">Choose Folder</button>
            <button id="import-submit" class="btn btn-accent" type="submit">Open</button>
          </div>
          <div class="import-hint">Paste a folder path. Project name defaults to the folder name.</div>
        </form>
      </div>
      <div class="sidebar-section sidebar-fill-section">
        <div class="section-label">Projects <span id="project-count" class="count-badge">0</span></div>
        <div id="project-list" class="project-list"></div>
      </div>
      <div class="sidebar-section sidebar-fill-section sessions-section">
        <div class="section-label">Sessions <span id="session-count" class="count-badge">0</span></div>
        <div id="session-list" class="session-list"></div>
      </div>
    </aside>
    <main class="workspace">
      <div class="workspace-bar">
        <div>
          <div class="workspace-kicker">Control room</div>
          <div id="workspace-title" class="workspace-title">Loading projects…</div>
          <div id="workspace-sub" class="workspace-sub">Manager on top, workers below, session detail on the right.</div>
        </div>
        <div id="workspace-meta" class="workspace-meta"></div>
      </div>
      <div class="control-room-grid">
        <section class="panel panel-tree">
          <div class="panel-header">
            <div class="panel-header-left">
              <div class="panel-kicker">Hierarchy</div>
              <h2>Project Tree</h2>
            </div>
            <div id="tree-state-badge" class="panel-badge">idle</div>
          </div>
          <div id="canvas" class="tree-canvas">Loading hierarchy…</div>
        </section>
        <section class="panel panel-focus detail-shell">
          <div id="detail" class="detail-empty">Click a node to open the inspector.</div>
        </section>
      </div>
    </main>
  </div>
  <script>
    function showFatalError(error) {
      try {
      const message = error && error.message ? error.message : String(error || 'Unknown frontend error');
      const title = document.getElementById('workspace-title');
      const sub = document.getElementById('workspace-sub');
      const canvas = document.getElementById('canvas');
      if (title) title.textContent = 'Frontend error';
      if (sub) sub.textContent = message;
      if (canvas) canvas.innerHTML = '<div class="tree-empty">' + message.replace(/[&<>\"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])) + '</div>';
      console.error(error);
      } catch(e) { console.error('showFatalError failed:', e, 'original:', error); }
    }
    window.addEventListener('error', event => showFatalError(event.error || event.message));
    window.addEventListener('unhandledrejection', event => showFatalError(event.reason));
    const state = {
      projects: [],
      selectedProject: null,
      selectedId: null,
      search: '',
      filter: 'all',
      detailMode: 'empty',
      detail: null,
      projectDetail: null,
      terminal: null,
      xtermPromise: null,
      agentDrafts: {},
      projectDrafts: {},
      boardSignature: '',
      detailSignature: '',
      projectDetailSignature: ''
    };

    const filters = [
      ['all', 'All'],
      ['review', 'Needs attention'],
      ['in_progress', 'In progress'],
      ['todo', 'Queued'],
      ['done', 'Done'],
      ['running', 'Running'],
      ['waiting', 'Waiting'],
    ];

    function esc(v) { return String(v == null ? '' : v).replace(/[&<>\"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }
    function fmtAge(s) {
      if (!Number.isFinite(s)) return 'n/a';
      if (s < 60) return s + 's';
      if (s < 3600) return Math.floor(s / 60) + 'm';
      if (s < 86400) return Math.floor(s / 3600) + 'h';
      return Math.floor(s / 86400) + 'd';
    }
    function badge(cls, text) {
      return '<span class="node-badge ' + cls + '">' + esc(String(text).replace('_', ' ')) + '</span>';
    }
    function rtBadge(v) { return badge('runtime-' + String(v || '').toLowerCase(), v || 'unknown'); }
    function atBadge(v) { return v ? badge('attention-' + String(v).toLowerCase(), v) : ''; }
    function stripVolatileFields(value) {
      if (Array.isArray(value)) return value.map(stripVolatileFields);
      if (!value || typeof value !== 'object') return value;
      return Object.fromEntries(
        Object.entries(value)
          .filter(([key]) => !['last_activity_age_seconds', 'last_activity_at', 'updated_at', 'last_output', 'last_output_preview', 'last_output_hash', 'conversation', 'events'].includes(key))
          .map(([key, item]) => [key, stripVolatileFields(item)])
      );
    }
    function stableStringify(value) {
      return JSON.stringify(stripVolatileFields(value));
    }
    function stripDetailVolatileFields(value) {
      if (Array.isArray(value)) return value.map(stripDetailVolatileFields);
      if (!value || typeof value !== 'object') return value;
      return Object.fromEntries(
        Object.entries(value)
          .filter(([key]) => !['last_activity_age_seconds', 'last_activity_at', 'updated_at', 'last_output', 'last_output_preview', 'last_output_hash', 'runtime_state', 'attention', 'conversation', 'events'].includes(key))
          .map(([key, item]) => [key, stripDetailVolatileFields(item)])
      );
    }
    function detailStableStringify(value) {
      return JSON.stringify(stripDetailVolatileFields(value));
    }
    function saveComposerFocus() {
      const active = document.activeElement;
      if (!active || (active.id !== 'prompt-text' && active.id !== 'project-prompt')) return null;
      return { id: active.id, start: active.selectionStart, end: active.selectionEnd };
    }
    function restoreComposerFocus(saved) {
      if (!saved) return;
      const next = document.getElementById(saved.id);
      if (!next) return;
      next.focus();
      if (typeof saved.start === 'number' && typeof saved.end === 'number') next.setSelectionRange(saved.start, saved.end);
    }
    function shouldStickToBottom(stream) {
      if (!stream) return true;
      return stream.scrollHeight - stream.scrollTop - stream.clientHeight < 48;
    }
    function messageLabel(item) {
      if (item.role === 'user') return 'you';
      if (item.role === 'assistant') return 'agent';
      return 'sys';
    }
    function renderConversation(items, emptyText) {
      const visibleItems = (items || []).filter(item => item.role === 'user' || item.role === 'assistant');
      if (!visibleItems.length) return '<div class="chat-empty">' + esc(emptyText) + '</div>';
      return visibleItems.map(item =>
        '<div class="message ' + esc(item.role || 'system') + '">' +
          '<div class="message-meta">' + esc(messageLabel(item)) + '</div>' +
          '<div class="message-bubble' + ((item.role === 'assistant' && item.kind === 'output') ? ' live' : '') + '">' + esc(item.text || '') + '</div>' +
        '</div>'
      ).join('');
    }
    function disposeTerminal() {
      if (!state.terminal) return;
      state.terminal.disposed = true;
      clearInterval(state.terminal.pollId || 0);
      clearTimeout(state.terminal.resizeTimer || 0);
      if (state.terminal.resizeObserver) state.terminal.resizeObserver.disconnect();
      if (state.terminal.ws) {
        try { state.terminal.ws.close(); } catch (_) {}
      }
      if (state.terminal.xterm) {
        try { state.terminal.xterm.dispose(); } catch (_) {}
      }
      state.terminal = null;
    }
    function setTerminalStatus(terminalState, message) {
      if (terminalState.status) terminalState.status.textContent = message;
    }
    function setTerminalFallbackVisibility(terminalState, visible) {
      if (terminalState.inputRow) terminalState.inputRow.hidden = !visible;
      if (terminalState.input) terminalState.input.disabled = !visible;
    }
    function loadScriptOnce(id, src) {
      const existing = document.getElementById(id);
      if (existing && existing.dataset.loaded === 'true') return Promise.resolve();
      if (existing && existing.dataset.failed === 'true') {
        existing.remove();
      } else if (existing) {
        return new Promise((resolve, reject) => {
          const timeoutId = setTimeout(() => reject(new Error('Timed out loading ' + src)), 4000);
          existing.addEventListener('load', () => {
            clearTimeout(timeoutId);
            resolve();
          }, { once: true });
          existing.addEventListener('error', () => {
            clearTimeout(timeoutId);
            existing.dataset.failed = 'true';
            reject(new Error('Failed loading ' + src));
          }, { once: true });
        });
      }
      return new Promise((resolve, reject) => {
        const script = document.createElement('script');
        script.id = id;
        script.src = src;
        script.defer = true;
        const timeoutId = setTimeout(() => {
          script.dataset.failed = 'true';
          reject(new Error('Timed out loading ' + src));
        }, 4000);
        script.addEventListener('load', () => {
          clearTimeout(timeoutId);
          script.dataset.loaded = 'true';
          resolve();
        }, { once: true });
        script.addEventListener('error', () => {
          clearTimeout(timeoutId);
          script.dataset.failed = 'true';
          reject(new Error('Failed loading ' + src));
        }, { once: true });
        document.head.appendChild(script);
      });
    }
    function loadStyleOnce(id, href) {
      if (document.getElementById(id)) return Promise.resolve();
      return new Promise((resolve, reject) => {
        const link = document.createElement('link');
        link.id = id;
        link.rel = 'stylesheet';
        link.href = href;
        link.addEventListener('load', () => resolve(), { once: true });
        link.addEventListener('error', () => reject(new Error('Failed loading ' + href)), { once: true });
        document.head.appendChild(link);
      });
    }
    async function loadXTerm() {
      if (window.Terminal && window.FitAddon && window.FitAddon.FitAddon) {
        return { Terminal: window.Terminal, FitAddon: window.FitAddon.FitAddon };
      }
      if (!state.xtermPromise) {
        state.xtermPromise = Promise.all([
          loadStyleOnce('xterm-css', 'https://cdn.jsdelivr.net/npm/@xterm/xterm@5.5.0/css/xterm.css'),
          loadScriptOnce('xterm-js', 'https://cdn.jsdelivr.net/npm/@xterm/xterm@5.5.0/lib/xterm.js'),
          loadScriptOnce('xterm-fit-js', 'https://cdn.jsdelivr.net/npm/@xterm/addon-fit@0.10.0/lib/addon-fit.js'),
        ]).then(() => ({ Terminal: window.Terminal, FitAddon: window.FitAddon && window.FitAddon.FitAddon })).catch(error => {
          state.xtermPromise = null;
          throw error;
        });
      }
      const loaded = await state.xtermPromise;
      if (!loaded.Terminal || !loaded.FitAddon) throw new Error('xterm failed to load');
      return loaded;
    }
    async function fetchTerminalSnapshot(sessionId) {
      const res = await fetch('/api/sessions/' + sessionId + '/terminal?lines=800');
      if (!res.ok) throw new Error('terminal snapshot failed');
      return await res.json();
    }
    async function sendTerminalInput(sessionId, text) {
      if (!text) return;
      await fetch('/api/sessions/' + sessionId + '/input', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ text }),
      }).catch(() => {});
    }
    function writeTerminalSnapshot(terminalState, output) {
      const text = output || '';
      if (text === terminalState.lastOutput) return;
      const surface = terminalState.surface;
      const shouldStick = surface.scrollTop + surface.clientHeight >= surface.scrollHeight - 32;
      terminalState.lastOutput = text;
      surface.textContent = text || 'No terminal output yet.';
      if (shouldStick) surface.scrollTop = surface.scrollHeight;
    }
    async function pollTerminal(sessionId, terminalState) {
      try {
        const data = await fetchTerminalSnapshot(sessionId);
        if (!state.terminal || state.terminal.sessionId !== sessionId) return;
        writeTerminalSnapshot(terminalState, data.output || '');
        setTerminalStatus(terminalState, data.running ? 'Snapshot fallback active. Enter sends a line.' : 'Runtime stopped. Resume to continue.');
      } catch (error) {
        setTerminalStatus(terminalState, 'Terminal snapshot unavailable. Existing controls still work.');
      }
    }
    function bindTerminalInput(sessionId, input, terminalState) {
      if (!input || input.dataset.boundSessionId === sessionId) return;
      input.dataset.boundSessionId = sessionId;
      input.addEventListener('keydown', async event => {
        if (event.key === 'Enter') {
          event.preventDefault();
          const text = input.value;
          input.value = '';
          if (text.trim()) {
            await sendTerminalInput(sessionId, text + '\\n');
            pollTerminal(sessionId, terminalState);
          }
        }
      });
    }
    function terminalWsUrl(sessionId) {
      const protocol = window.location.protocol === 'https:' ? 'wss:' : 'ws:';
      return protocol + '//' + window.location.host + '/ws/sessions/' + encodeURIComponent(sessionId) + '/terminal';
    }
    function cleanupInteractiveTerminal(terminalState) {
      clearInterval(terminalState.pollId || 0);
      clearTimeout(terminalState.resizeTimer || 0);
      if (terminalState.resizeObserver) {
        terminalState.resizeObserver.disconnect();
        terminalState.resizeObserver = null;
      }
      if (terminalState.ws) {
        try { terminalState.ws.close(); } catch (_) {}
        terminalState.ws = null;
      }
      if (terminalState.xterm) {
        try { terminalState.xterm.dispose(); } catch (_) {}
        terminalState.xterm = null;
      }
      terminalState.fitAddon = null;
    }
    function startSnapshotFallback(sessionId, terminalState, message) {
      if (!state.terminal || state.terminal !== terminalState || terminalState.disposed) return;
      cleanupInteractiveTerminal(terminalState);
      terminalState.mode = 'snapshot';
      terminalState.surface.classList.remove('interactive');
      terminalState.surface.textContent = 'Loading terminal snapshot...';
      terminalState.lastOutput = '';
      setTerminalFallbackVisibility(terminalState, true);
      bindTerminalInput(sessionId, terminalState.input, terminalState);
      setTerminalStatus(terminalState, message || 'Interactive terminal unavailable. Using snapshot fallback.');
      if (terminalState.input) terminalState.input.focus();
      pollTerminal(sessionId, terminalState);
      terminalState.pollId = setInterval(() => pollTerminal(sessionId, terminalState), 1000);
    }
    function sendTerminalResize(terminalState) {
      if (!terminalState || !terminalState.xterm || !terminalState.fitAddon || !terminalState.ws || terminalState.ws.readyState !== WebSocket.OPEN) return;
      terminalState.fitAddon.fit();
      terminalState.ws.send(JSON.stringify({
        type: 'resize',
        cols: terminalState.xterm.cols,
        rows: terminalState.xterm.rows,
      }));
    }
    async function startInteractiveTerminal(sessionId, terminalState) {
      const loaded = await loadXTerm();
      if (!state.terminal || state.terminal !== terminalState || terminalState.disposed) return;
      setTerminalFallbackVisibility(terminalState, false);
      terminalState.mode = 'interactive';
      terminalState.surface.classList.add('interactive');
      terminalState.surface.textContent = '';
      const xterm = new loaded.Terminal({
        cursorBlink: true,
        fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace',
        fontSize: 12,
        lineHeight: 1.25,
        scrollback: 5000,
        theme: {
          background: '#09090b',
          foreground: '#edf2ff',
          cursor: '#6aa6ff',
          selectionBackground: 'rgba(106, 166, 255, 0.22)',
        },
      });
      const fitAddon = new loaded.FitAddon();
      xterm.loadAddon(fitAddon);
      xterm.open(terminalState.surface);
      terminalState.xterm = xterm;
      terminalState.fitAddon = fitAddon;
      terminalState.decoder = new TextDecoder();
      terminalState.everConnected = false;
      xterm.focus();
      const ws = new WebSocket(terminalWsUrl(sessionId));
      ws.binaryType = 'arraybuffer';
      terminalState.ws = ws;
      xterm.onData(data => {
        if (ws.readyState === WebSocket.OPEN) ws.send(JSON.stringify({ type: 'input', data }));
      });
      terminalState.resizeObserver = new ResizeObserver(() => {
        if (terminalState.resizeTimer) clearTimeout(terminalState.resizeTimer);
        terminalState.resizeTimer = setTimeout(() => sendTerminalResize(terminalState), 50);
      });
      terminalState.resizeObserver.observe(terminalState.surface);
      ws.addEventListener('open', () => {
        terminalState.everConnected = true;
        setTerminalStatus(terminalState, 'Interactive tmux terminal attached.');
        setTimeout(() => sendTerminalResize(terminalState), 0);
      });
      ws.addEventListener('message', event => {
        if (typeof event.data === 'string') {
          try {
            const data = JSON.parse(event.data);
            if (data.type === 'status') setTerminalStatus(terminalState, data.message || 'Interactive terminal connected.');
          } catch (_) {}
          return;
        }
        if (terminalState.xterm) terminalState.xterm.write(terminalState.decoder.decode(event.data, { stream: true }));
      });
      ws.addEventListener('close', () => {
        if (!state.terminal || state.terminal !== terminalState || terminalState.disposed) return;
        startSnapshotFallback(
          sessionId,
          terminalState,
          terminalState.everConnected ? 'Interactive session closed. Using snapshot fallback.' : 'Interactive terminal unavailable. Using snapshot fallback.'
        );
      });
      ws.addEventListener('error', () => {
        setTerminalStatus(terminalState, 'Interactive terminal error. Trying snapshot fallback...');
      });
      terminalState.surface.addEventListener('click', () => {
        if (terminalState.xterm) terminalState.xterm.focus();
      });
    }
    function mountTerminal(sessionId) {
      const surface = document.getElementById('terminal-surface');
      const input = document.getElementById('terminal-input');
      const inputRow = document.getElementById('terminal-input-row');
      const status = document.getElementById('terminal-status');
      if (!surface || !sessionId) {
        disposeTerminal();
        return;
      }
      if (state.terminal && state.terminal.sessionId === sessionId && state.terminal.mode === 'snapshot') {
        state.terminal.surface = surface;
        state.terminal.input = input;
        state.terminal.inputRow = inputRow;
        state.terminal.status = status;
        surface.classList.remove('interactive');
        surface.textContent = state.terminal.lastOutput || 'Loading terminal snapshot...';
        surface.scrollTop = surface.scrollHeight;
        setTerminalFallbackVisibility(state.terminal, true);
        bindTerminalInput(sessionId, input, state.terminal);
        return;
      }
      disposeTerminal();
      surface.textContent = 'Loading terminal...';
      if (status) status.textContent = 'Connecting interactive tmux terminal...';
      const terminalState = {
        sessionId,
        surface,
        input,
        inputRow,
        status,
        lastOutput: '',
        pollId: 0,
        resizeTimer: 0,
        resizeObserver: null,
        decoder: null,
        ws: null,
        xterm: null,
        fitAddon: null,
        mode: 'loading',
        everConnected: false,
        disposed: false,
      };
      state.terminal = terminalState;
      startInteractiveTerminal(sessionId, terminalState).catch(() => {
        startSnapshotFallback(sessionId, terminalState, 'Interactive terminal failed to start. Using snapshot fallback.');
      });
    }
    function matchesCard(card) {
      const passesFilter = state.filter === 'all' || card.board_column === state.filter || card.runtime_state === state.filter || card.attention === state.filter;
      if (!passesFilter) return false;
      if (!state.search) return true;
      return [card.project, card.name, card.harness, card.workdir, card.command_text, card.tmux_session, card.last_output_preview].join(' ').toLowerCase().includes(state.search);
    }
    function projectCards(project) {
      return Object.values(project.columns).flat();
    }
    function viewProjects() {
      return state.projects.map(project => {
        const columns = {};
        let visibleCount = 0;
        Object.entries(project.columns).forEach(([key, cards]) => {
          columns[key] = cards.filter(matchesCard);
          visibleCount += columns[key].length;
        });
        const visibleManager = project.manager && matchesCard(project.manager) ? project.manager : null;
        return {
          ...project,
          manager: visibleManager,
          columns,
          visibleCount: visibleCount + (visibleManager ? 1 : 0),
          visibleCards: Object.values(columns).flat(),
        };
      }).filter(project => project.visibleCount > 0 || project.project === state.selectedProject);
    }
    function visibleCards() { return viewProjects().flatMap(project => project.visibleCards); }
    function selectedProjectView() {
      const projects = viewProjects();
      if (!projects.length) return null;
      return projects.find(project => project.project === state.selectedProject) || projects[0];
    }
    function projectAttentionCount(project) {
      return project.columns.review.length;
    }
    function projectSessionNodes(project) {
      const sessions = [];
      if (project.manager && matchesCard(project.manager)) sessions.push(project.manager);
      ['review', 'in_progress', 'todo', 'done'].forEach(key => {
        project.columns[key].forEach(card => sessions.push(card));
      });
      return sessions;
    }
    function projectWorkerNodes(project) {
      const sessions = [];
      ['review', 'in_progress', 'todo', 'done'].forEach(key => {
        project.columns[key].forEach(card => sessions.push(card));
      });
      return sessions;
    }
    function currentAgentDraft() {
      return state.selectedId ? (state.agentDrafts[state.selectedId] || '') : '';
    }
    function currentProjectDraft() {
      return state.selectedProject ? (state.projectDrafts[state.selectedProject] || '') : '';
    }
    function resetDetailState() {
      state.detailMode = 'empty';
      state.selectedId = null;
      state.detail = null;
      state.detailSignature = '';
      state.projectDetail = null;
      state.projectDetailSignature = '';
    }
    function closeDetail() {
      resetDetailState();
      renderSidebar();
      renderDetail();
      renderCanvas();
    }
    function ensureSelection() {
      const projects = viewProjects();
      if (!projects.length) {
        state.selectedProject = null;
        resetDetailState();
        return;
      }
      if (!state.selectedProject || !projects.some(project => project.project === state.selectedProject)) {
        state.selectedProject = projects[0].project;
      }
      const currentProject = selectedProjectView();
      if (state.selectedId && currentProject && !projectSessionNodes(currentProject).some(card => card.id === state.selectedId)) {
        if (state.detailMode === 'agent') resetDetailState();
        else state.selectedId = null;
      }
      if (state.detailMode === 'project' && currentProject && currentProject.project !== state.selectedProject) {
        resetDetailState();
      }
    }
    function renderStats() {
      const cards = visibleCards();
      const running = cards.filter(card => card.runtime_state === 'running').length;
      const review = cards.filter(card => card.board_column === 'review').length;
      const activeProjects = viewProjects().length;
      document.getElementById('stats').innerHTML =
        '<span class="stat-chip"><span class="dot blue"></span>' + activeProjects + ' projects</span>' +
        '<span class="stat-chip"><span class="dot green"></span>' + running + ' running</span>' +
        (review ? '<span class="stat-chip"><span class="dot yellow"></span>' + review + ' review</span>' : '<span class="stat-chip"><span class="dot yellow"></span>0 review</span>') +
        '<span class="stat-chip">' + cards.length + ' workers</span>';
    }
    function renderFilters() {
      const root = document.getElementById('filters');
      root.innerHTML = filters.map(([value, label]) =>
        '<button class="filter-chip' + (state.filter === value ? ' active' : '') + '" data-filter="' + value + '">' + esc(label) + '</button>'
      ).join('');
      root.querySelectorAll('[data-filter]').forEach(button => {
        button.addEventListener('click', () => {
          state.filter = button.dataset.filter;
          renderSidebar();
          renderCanvas();
          renderDetail();
        });
      });
    }
    function renderSidebar() {
      ensureSelection();
      renderStats();
      renderFilters();
      const projects = viewProjects();
      const root = document.getElementById('project-list');
      const sessionRoot = document.getElementById('session-list');
      document.getElementById('project-count').textContent = String(projects.length);
      if (!projects.length) {
        root.innerHTML = '<div class="detail-empty" style="height:auto;padding:18px">No projects match the current search or filters.</div>';
        sessionRoot.innerHTML = '<div class="detail-empty" style="height:auto;padding:18px">Select a project to inspect its sessions.</div>';
        document.getElementById('session-count').textContent = '0';
        renderWorkspaceMeta();
        return;
      }
      root.innerHTML = projects.map(project =>
        '<button class="project-item' + (project.project === state.selectedProject ? ' active' : '') + '" data-project="' + esc(project.project) + '">' +
          '<div class="project-item-info">' +
            '<div class="project-title">' + esc(project.project) + '</div>' +
            '<div class="project-sub">' + esc(project.columns.in_progress.length) + ' active, ' + esc(project.agent_count) + ' total workers</div>' +
          '</div>' +
          '<span class="node-badge ' + (project.manager ? ('runtime-' + esc(project.manager.runtime_state || 'idle')) : 'attention-waiting') + '">' + esc(project.manager ? (project.manager.runtime_state || 'idle') : 'no manager') + '</span>' +
        '</button>'
      ).join('');
      root.querySelectorAll('[data-project]').forEach(button => {
        button.addEventListener('click', () => {
          if (state.selectedProject !== button.dataset.project) {
            state.selectedProject = button.dataset.project;
            closeDetail();
          }
          renderSidebar();
          renderCanvas();
        });
      });

      const project = selectedProjectView();
      const sessions = project ? projectSessionNodes(project) : [];
      document.getElementById('session-count').textContent = String(sessions.length);
      if (!project) {
        sessionRoot.innerHTML = '<div class="detail-empty" style="height:auto;padding:18px">Select a project to inspect its sessions.</div>';
      } else if (!sessions.length) {
        sessionRoot.innerHTML = '<div class="detail-empty" style="height:auto;padding:18px">No sessions match the current filters.</div>';
      } else {
        sessionRoot.innerHTML = sessions.map(card =>
          '<button class="session-item' + (nodeIsActiveAgent(card.id) ? ' active' : '') + '" data-agent-id="' + esc(card.id) + '">' +
            '<div class="session-item-info">' +
              '<div class="session-name">' + esc(card.name) + '</div>' +
              '<div class="session-subtitle">' + esc(card.is_project_manager ? 'general agent' : (card.short_id + ' • ' + card.harness)) + '</div>' +
            '</div>' +
            '<span class="node-badge runtime-' + esc(card.runtime_state || 'idle') + '">' + esc(card.runtime_state || 'idle') + '</span>' +
          '</button>'
        ).join('');
        sessionRoot.querySelectorAll('[data-agent-id]').forEach(button => {
          button.addEventListener('click', () => selectAgent(button.dataset.agentId));
        });
      }
      renderWorkspaceMeta();
    }
    function renderWorkspaceMeta() {
      const project = selectedProjectView();
      const title = document.getElementById('workspace-title');
      const sub = document.getElementById('workspace-sub');
      const meta = document.getElementById('workspace-meta');
      if (!project) {
        title.textContent = 'No matching project';
        sub.textContent = 'Adjust your search or filters to bring a project back into focus.';
        meta.innerHTML = '';
        return;
      }
      title.textContent = project.display_name;
      sub.textContent = 'Left rail sets the project. The tree mirrors the general agent and its worker sessions.';
      meta.innerHTML =
        '<span class="summary-pill"><strong>' + project.agent_count + '</strong> workers</span>' +
        '<span class="summary-pill"><strong>' + project.columns.review.length + '</strong> need attention</span>' +
        '<span class="summary-pill"><strong>' + project.columns.in_progress.length + '</strong> active now</span>' +
        '<span class="summary-pill mono">' + esc(project.workdirs[0] || '') + '</span>';
    }
    function nodeIsActiveAgent(id) {
      return state.detailMode === 'agent' && state.selectedId === id;
    }
    function renderAgentNode(card) {
      const nodeClass = 'tree-node' + (card.is_project_manager ? ' is-manager' : '') + (nodeIsActiveAgent(card.id) ? ' active' : '');
      return '<button class="' + nodeClass + '" data-agent-id="' + esc(card.id) + '">' +
        '<div class="agent-head">' +
          '<div>' +
            '<div class="node-kicker">' + esc(card.is_project_manager ? 'manager' : 'worker') + '</div>' +
            '<div class="agent-name">' + esc(card.name) + '</div>' +
            '<div class="agent-meta"><span>' + esc(card.harness) + '</span><span>' + esc(card.agent_state) + '</span><span>' + esc(fmtAge(card.last_activity_age_seconds)) + ' ago</span></div>' +
          '</div>' +
          '<div class="node-badges">' + rtBadge(card.runtime_state) + atBadge(card.attention) + '</div>' +
        '</div>' +
        '<div class="node-sub">' + esc(card.tmux_session || card.workdir || '') + '</div>' +
        (card.last_output_preview ? '<div class="agent-preview mono">' + esc(card.last_output_preview) + '</div>' : '') +
      '</button>';
    }
    function renderCanvas() {
      ensureSelection();
      const root = document.getElementById('canvas');
      const badge = document.getElementById('tree-state-badge');
      const project = selectedProjectView();
      if (!project) {
        root.className = 'tree-canvas';
        root.innerHTML = '<div class="tree-empty">No project matches the current search or filters.</div>';
        badge.className = 'panel-badge';
        badge.textContent = 'idle';
        return;
      }
      const workers = projectWorkerNodes(project);
      const manager = project.manager && matchesCard(project.manager) ? project.manager : null;
      badge.className = 'panel-badge ' + (manager ? ('runtime-' + (manager.runtime_state || 'idle')) : 'attention-waiting');
      badge.textContent = manager ? (manager.runtime_state || 'idle') : 'no manager';
      root.className = 'tree-canvas';
      if (!manager && !workers.length) {
        root.innerHTML = '<div class="tree-empty">No terminal sessions match the current filters for this project.</div>';
      } else {
        root.innerHTML = '<div class="tree-root"><div class="tree-manager-stack">' +
          (manager ? renderAgentNode(manager) : '<div class="tree-empty">Start the general agent for this project to anchor the tree.</div>') +
          (workers.length
            ? '<div class="tree-branch-line"></div><div class="tree-children">' + workers.map(card => '<div class="tree-child-wrap">' + renderAgentNode(card) + '</div>').join('') + '</div>'
            : (manager ? '<div class="tree-empty">The general agent is live. Resume or create workers to grow the tree.</div>' : '')) +
        '</div></div>';
      }

      root.querySelectorAll('[data-agent-id]').forEach(button => {
        button.addEventListener('click', () => {
          selectAgent(button.dataset.agentId);
        });
      });
    }
    async function selectAgent(id) {
      state.selectedId = id;
      state.detailMode = 'agent';
      state.detail = null;
      state.detailSignature = '';
      renderSidebar();
      renderCanvas();
      renderDetail();
      const detail = await fetchDetail(id);
      state.detail = detail;
      state.detailSignature = detailStableStringify(detail);
      renderSidebar();
      renderCanvas();
      renderDetail();
    }
    async function openProjectNode(project) {
      state.selectedProject = project;
      state.selectedId = null;
      state.detailMode = 'project';
      state.projectDetail = null;
      state.projectDetailSignature = '';
      renderSidebar();
      renderCanvas();
      renderDetail();
      const detail = await fetchProjectDetail(project);
      state.projectDetail = detail;
      state.projectDetailSignature = detailStableStringify(detail);
      renderSidebar();
      renderCanvas();
      renderDetail();
    }
    async function importProject(workdir, projectName) {
      const res = await fetch('/api/projects/import', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ workdir, project: projectName, harness: 'shell' }),
      });
      if (!res.ok) {
        const data = await res.json().catch(() => ({ error: 'Import failed' }));
        throw new Error(data.error || 'Import failed');
      }
      const detail = await res.json();
      state.selectedProject = detail.project;
      state.selectedId = null;
      state.detailMode = 'project';
      state.projectDetail = detail;
      state.projectDetailSignature = detailStableStringify(detail);
      state.detail = null;
      state.detailSignature = '';
      state.projects = await fetchBoard();
      state.boardSignature = stableStringify(state.projects);
      renderSidebar();
      renderCanvas();
      renderDetail();
    }
    function bindSharedDetailEvents(root) {
      root.querySelectorAll('[data-copy]').forEach(button => {
        button.addEventListener('click', async () => {
          await navigator.clipboard.writeText(button.dataset.copy);
          const previous = button.textContent;
          button.textContent = 'Copied';
          setTimeout(() => { button.textContent = previous; }, 1200);
        });
      });
      root.querySelectorAll('[data-close-detail]').forEach(button => {
        button.addEventListener('click', () => closeDetail());
      });
    }
    function renderAgentDetail(root, detail) {
      const isManager = detail.is_project_manager;
      root.className = 'detail';
      root.innerHTML =
        '<div class="detail-header">' +
          '<div class="detail-head-row">' +
            '<div class="detail-head-main">' +
              '<div class="panel-kicker">' + esc(isManager ? 'General agent' : 'Worker') + '</div>' +
              '<div class="detail-name">' + esc(detail.name) + '</div>' +
            '</div>' +
            '<div class="focus-header-actions">' +
              '<button class="worker-action" data-agent-action="stop">Stop</button>' +
              '<button class="worker-action is-danger" data-agent-action="kill">Kill</button>' +
              '<button class="worker-action is-danger" data-agent-action="delete">Delete</button>' +
              rtBadge(detail.runtime_state) +
              atBadge(detail.attention) +
              '<button class="detail-close" data-close-detail="true">\u00D7</button>' +
            '</div>' +
          '</div>' +
        '</div>' +
        '<div class="detail-header-body">' +
          '<div class="detail-meta-compact">' +
            '<span>' + esc(detail.command_text || '') + '</span>' +
            '<span>' + esc(detail.project) + '</span>' +
            '<span>' + esc(detail.harness) + '</span>' +
            '<span>' + esc(fmtAge(detail.last_activity_age_seconds)) + ' ago</span>' +
            '<span>' + esc(detail.workdir) + '</span>' +
          '</div>' +
          '<div class="actions">' +
            '<button class="btn btn-accent" data-agent-action="resume">Resume</button>' +
            '<select id="agent-state" class="state-select">' +
              ['active', 'idle', 'finished', 'failed', 'archived'].map(value => '<option value="' + value + '"' + (value === detail.agent_state ? ' selected' : '') + '>' + value + '</option>').join('') +
            '</select>' +
            '<button class="btn" data-agent-action="state">Set</button>' +
            '<button class="btn" data-copy="' + esc(detail.attach_command) + '">Copy attach cmd</button>' +
          '</div>' +
        '</div>' +
        '<div class="terminal-shell" id="terminal-shell">' +
          '<div id="terminal-surface" class="terminal-surface">Loading terminal...</div>' +
          '<div id="terminal-input-row" class="terminal-input-row"><span class="terminal-prompt">›</span><input id="terminal-input" class="terminal-input" autocomplete="off" spellcheck="false" placeholder="type a line and press Enter"></div>' +
          '<div id="terminal-status" class="terminal-status">Connecting to tmux...</div>' +
        '</div>';
      root.querySelectorAll('[data-agent-action]').forEach(button => {
        button.addEventListener('click', async () => {
          const action = button.dataset.agentAction;
          let payload = {};
          if (action === 'send') {
            const text = document.getElementById('prompt-text').value.trim();
            if (!text) return;
            payload = { text };
          }
          if (action === 'state') payload = { state: document.getElementById('agent-state').value };
          await runAgentAction(action, payload);
        });
      });
      const promptInput = document.getElementById('prompt-text');
      if (promptInput) {
        promptInput.addEventListener('input', event => {
          if (state.selectedId) state.agentDrafts[state.selectedId] = event.target.value;
        });
        promptInput.addEventListener('keydown', event => {
          if (event.key === 'Enter' && !event.shiftKey) {
            event.preventDefault();
            const text = promptInput.value.trim();
            if (text) runAgentAction('send', { text });
          }
        });
      }
      mountTerminal(detail.id);
      bindSharedDetailEvents(root);
    }
    function renderProjectDetail(root, detail) {
      const manager = detail.manager_detail;
      root.className = 'detail';
      root.innerHTML =
        '<div class="detail-header">' +
          '<div class="detail-head-row">' +
            '<div class="detail-head-main">' +
              '<div class="panel-kicker">Project</div>' +
              '<div class="detail-name">' + esc(detail.display_name) + '</div>' +
            '</div>' +
            '<div class="focus-header-actions">' +
              '<span class="panel-badge state-running">' + esc(String(detail.agent_count || 0)) + ' workers</span>' +
              '<button class="detail-close" data-close-detail="true">\u00D7</button>' +
            '</div>' +
          '</div>' +
        '</div>' +
        '<div class="detail-header-body">' +
          '<div class="detail-meta-compact">' +
            '<span>' + esc(detail.workdirs[0] || '') + '</span>' +
            '<span>' + esc(manager ? manager.name : 'no general agent') + '</span>' +
            '<span>' + esc(String(detail.counts.review || 0)) + ' review</span>' +
            '<span>' + esc(String(detail.counts.in_progress || 0)) + ' active</span>' +
            '<span>' + esc(String(detail.counts.todo || 0)) + ' queued</span>' +
            '<span>' + esc(String(detail.counts.done || 0)) + ' done</span>' +
          '</div>' +
          '<div class="actions">' +
            '<select id="harness-select" style="background:var(--surface);color:var(--text);border:1px solid var(--border);border-radius:6px;padding:4px 8px;font-size:13px;">' +
              '<option value="shell">Shell</option>' +
              '<option value="opencode">OpenCode</option>' +
              '<option value="claude">Claude</option>' +
              '<option value="codex">Codex</option>' +
              '<option value="pi">Pi</option>' +
            '</select>' +
            '<button class="btn btn-accent" data-project-action="ensure">' + (manager ? 'Restart if needed' : 'Start general agent') + '</button>' +
            (manager ? '<button class="btn" data-open-manager="' + esc(manager.id) + '">Open general agent</button>' : '') +
            '<button class="btn btn-danger" data-project-action="delete">Delete project</button>' +
          '</div>' +
        '</div>' +
        (manager
          ? '<div class="terminal-shell" id="terminal-shell"><div id="terminal-surface" class="terminal-surface">Loading terminal...</div><div id="terminal-input-row" class="terminal-input-row"><span class="terminal-prompt">›</span><input id="terminal-input" class="terminal-input" autocomplete="off" spellcheck="false" placeholder="type a line and press Enter"></div><div id="terminal-status" class="terminal-status">Connecting to tmux...</div></div>'
          : '<div class="chat-stream" id="chat-stream">' + renderConversation([], 'Start the general agent for this project to route work from here.') + '</div>' +
            '<div class="composer-bar"><div class="prompt-area"><div class="composer-wrap"><span class="composer-prompt">\u203A</span><textarea id="project-prompt" placeholder="message project general\u2026">' + esc(currentProjectDraft()) + '</textarea></div><button class="btn btn-accent" data-project-action="send">Run</button></div></div>'
        );
      root.querySelectorAll('[data-project-action]').forEach(button => {
        button.addEventListener('click', async () => {
          const action = button.dataset.projectAction;
          let payload = {};
          if (action === 'send') {
            const text = document.getElementById('project-prompt').value.trim();
            if (!text) return;
            payload = { text };
          }
          const harnessSelect = document.getElementById('harness-select');
          if (harnessSelect) payload.harness = harnessSelect.value;
          await runProjectAction(action, payload);
        });
      });
      const projectPromptInput = document.getElementById('project-prompt');
      if (projectPromptInput) {
        projectPromptInput.addEventListener('input', event => {
          if (state.selectedProject) state.projectDrafts[state.selectedProject] = event.target.value;
        });
        projectPromptInput.addEventListener('keydown', event => {
          if (event.key === 'Enter' && !event.shiftKey) {
            event.preventDefault();
            const text = projectPromptInput.value.trim();
            if (text) runProjectAction('send', { text });
          }
        });
      }
      root.querySelectorAll('[data-open-manager]').forEach(button => {
        button.addEventListener('click', () => selectAgent(button.dataset.openManager));
      });
      if (manager) mountTerminal(manager.id);
      else disposeTerminal();
      bindSharedDetailEvents(root);
    }
    function renderDetail() {
      const root = document.getElementById('detail');
      const previousStream = document.getElementById('chat-stream');
      const stickToBottom = shouldStickToBottom(previousStream);
      const savedComposer = saveComposerFocus();
      if (state.detailMode === 'agent' && state.selectedId && !state.detail) {
        disposeTerminal();
        root.className = 'detail-empty';
        root.innerHTML = 'Loading inspector…';
        return;
      }
      if (state.detailMode === 'project' && state.selectedProject && !state.projectDetail) {
        disposeTerminal();
        root.className = 'detail-empty';
        root.innerHTML = 'Loading project inspector…';
        return;
      }
      if (state.detailMode === 'agent' && state.detail && state.selectedId) {
        renderAgentDetail(root, state.detail);
        const nextStream = document.getElementById('chat-stream');
        if (stickToBottom && nextStream) nextStream.scrollTop = nextStream.scrollHeight;
        restoreComposerFocus(savedComposer);
        return;
      }
      if (state.detailMode === 'project' && state.projectDetail && state.selectedProject) {
        renderProjectDetail(root, state.projectDetail);
        const nextStream = document.getElementById('chat-stream');
        if (stickToBottom && nextStream) nextStream.scrollTop = nextStream.scrollHeight;
        restoreComposerFocus(savedComposer);
        return;
      }
      disposeTerminal();
      root.className = 'detail-empty';
      root.innerHTML = 'Click a node to open the inspector.';
    }
    async function runAgentAction(action, payload = {}) {
      if (action === 'delete') {
        const target = state.detail && state.detail.name ? state.detail.name : 'this session';
        if (!window.confirm('Delete ' + target + ' and remove its tracked session?')) return;
      }
      const res = await fetch('/api/sessions/' + state.selectedId + '/' + action, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      if (!res.ok) {
        const data = await res.json().catch(() => ({ error: 'Request failed' }));
        alert(data.error || 'Request failed');
        return;
      }
      if (action === 'delete') {
        const data = await res.json();
        state.projects = data.projects || [];
        state.boardSignature = stableStringify(state.projects);
        resetDetailState();
        renderSidebar();
        renderCanvas();
        renderDetail();
        return;
      }
      if (action === 'send' && state.selectedId) state.agentDrafts[state.selectedId] = '';
      await refreshData();
    }
    async function runProjectAction(action, payload = {}) {
      if (action === 'delete') {
        const projectName = state.selectedProject || 'this project';
        if (!window.confirm('Delete project ' + projectName + ' and remove all of its tracked sessions?')) return;
      }
      if (action === 'delete') {
        const res = await fetch('/api/projects/' + encodeURIComponent(state.selectedProject) + '/delete', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ force: true }),
        });
        if (!res.ok) {
          const data = await res.json().catch(() => ({ error: 'Request failed' }));
          alert(data.error || 'Request failed');
          return;
        }
        const data = await res.json();
        state.projects = data.projects || [];
        state.boardSignature = stableStringify(state.projects);
        resetDetailState();
        renderSidebar();
        renderCanvas();
        renderDetail();
        return;
      }
      const res = await fetch('/api/projects/' + encodeURIComponent(state.selectedProject) + '/manager/' + action, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      if (!res.ok) {
        const data = await res.json().catch(() => ({ error: 'Request failed' }));
        alert(data.error || 'Request failed');
        return;
      }
      state.projectDetail = await res.json();
      state.projectDetailSignature = detailStableStringify(state.projectDetail);
      if (action === 'send' && state.selectedProject) state.projectDrafts[state.selectedProject] = '';
      state.projects = await fetchBoard();
      state.boardSignature = stableStringify(state.projects);
      renderSidebar();
      renderCanvas();
      renderDetail();
    }
    async function fetchBoard() {
      const res = await fetch('/api/board');
      if (!res.ok) throw new Error('Board fetch failed: ' + res.status);
      const data = await res.json();
      return data.projects || [];
    }
    async function fetchDetail(id) {
      if (!id) return null;
      const res = await fetch('/api/sessions/' + id);
      if (!res.ok) return null;
      return await res.json();
    }
    async function fetchProjectDetail(project) {
      if (!project) return null;
      const res = await fetch('/api/projects/' + encodeURIComponent(project));
      if (!res.ok) return null;
      return await res.json();
    }
    async function chooseDirectory() {
      const res = await fetch('/api/projects/choose-directory');
      if (!res.ok) {
        const data = await res.json().catch(() => ({ error: 'Folder picker failed' }));
        throw new Error(data.error || 'Folder picker failed');
      }
      const data = await res.json();
      return data.selection || null;
    }
    async function refreshData() {
      let board;
      try { board = await fetchBoard(); } catch(e) { console.error('[agentmux] fetchBoard failed:', e); throw e; }
      const boardSignature = stableStringify(board);
      const boardChanged = boardSignature !== state.boardSignature;
      if (boardChanged) {
        state.projects = board;
        state.boardSignature = boardSignature;
        renderSidebar();
        renderCanvas();
      }
      if (state.detailMode === 'project' && state.selectedProject) {
        const detail = await fetchProjectDetail(state.selectedProject);
        const signature = detailStableStringify(detail);
        if (signature !== state.projectDetailSignature) {
          state.projectDetail = detail;
          state.projectDetailSignature = signature;
          renderDetail();
        }
      }
      if (state.detailMode === 'agent' && state.selectedId) {
        const detail = await fetchDetail(state.selectedId);
        const signature = detailStableStringify(detail);
        if (signature !== state.detailSignature) {
          state.detail = detail;
          state.detailSignature = signature;
          renderDetail();
        }
      }
      if (!boardChanged && state.detailMode === 'empty') {
        renderDetail();
      }
    }
    document.getElementById('search').addEventListener('input', event => {
      state.search = event.target.value.trim().toLowerCase();
      renderSidebar();
      renderCanvas();
      renderDetail();
    });
    document.getElementById('import-form').addEventListener('submit', async event => {
      event.preventDefault();
      const workdirInput = document.getElementById('import-workdir');
      const projectInput = document.getElementById('import-project');
      const chooseButton = document.getElementById('choose-folder');
      const submitButton = document.getElementById('import-submit');
      const workdir = workdirInput.value.trim();
      const project = projectInput.value.trim();
      if (!workdir) {
        alert('Project folder path is required.');
        workdirInput.focus();
        return;
      }
      submitButton.disabled = true;
      chooseButton.disabled = true;
      try {
        await importProject(workdir, project);
      } catch (error) {
        alert(error.message || String(error));
        return;
      } finally {
        submitButton.disabled = false;
        chooseButton.disabled = false;
      }
    });
    document.getElementById('choose-folder').addEventListener('click', async () => {
      const workdirInput = document.getElementById('import-workdir');
      const projectInput = document.getElementById('import-project');
      const chooseButton = document.getElementById('choose-folder');
      const submitButton = document.getElementById('import-submit');
      chooseButton.disabled = true;
      submitButton.disabled = true;
      try {
        const selection = await chooseDirectory();
        if (!selection) return;
        workdirInput.value = selection.workdir || '';
        if (!projectInput.value.trim()) projectInput.value = selection.project || '';
      } catch (error) {
        alert(error.message || String(error));
      } finally {
        chooseButton.disabled = false;
        submitButton.disabled = false;
      }
    });
    refreshData().catch(showFatalError);
    setInterval(() => refreshData().catch(showFatalError), 1000);
  </script>
</body>
</html>
"""
