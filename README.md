# agentmux

Small local control plane for terminal AI agents.

`agentmux` uses `tmux` to keep runtimes alive and SQLite to track durable agent records.

## Requirements

- `python3`
- `tmux`

## What it is

Raw `tmux` gives you persistence, but not supervision.

`agentmux` adds a control plane on top of `tmux` so you can manage agents as durable workers instead of manually juggling terminal session names.

Core model:

- `tmux` is the runtime substrate
- `agentmux` is the supervision layer
- one agent is one durable worker identity
- one runtime is the current tmux-backed terminal session for that agent

## Three surfaces

`agentmux` has three operator surfaces:

1. CLI: global `agentmux` command for creating and supervising agents
2. Skill: global OpenCode skill so any agent knows how to use `agentmux`
3. Web UI: local browser dashboard for project boards and terminal supervision

## Quick start

Install the CLI:

```bash
./agentmux install
```

Install the global skill:

```bash
./agentmux install-skill
```

Start the web UI:

```bash
agentmux web --open
```

After installing or updating the skill, restart OpenCode.

Full command reference:

- see [`documentation.md`](./documentation.md)

## Main commands

```bash
./agentmux install
./agentmux new --harness shell --agent demo --prompt "echo hello"
./agentmux import --agent imported-opencode --tmux-session my-oc --harness opencode --session-id ses_abc123
./agentmux ls
./agentmux show demo
./agentmux send demo "pwd"
./agentmux logs demo
./agentmux discover
./agentmux attach demo
./agentmux stop demo
./agentmux kill demo
./agentmux resume demo
./agentmux state demo finished
./agentmux delete demo
./agentmux events --session demo
./agentmux watch
./agentmux console
./agentmux web --open
```

## CLI install

Install `agentmux` as a global user-local command with one command:

```bash
./agentmux install
```

By default this creates a tiny wrapper at `~/.local/bin/agentmux` that points back to this checkout.

If `~/.local/bin` is not on your `PATH`, add this to your shell profile:

```bash
export PATH="$HOME/.local/bin:$PATH"
```

You can choose another install directory:

```bash
./agentmux install --bin-dir /usr/local/bin
```

After install, use it from any repo:

```bash
agentmux web --open
agentmux ls
agentmux new --harness shell --agent my-worker
```

## Skill install

Install the global `agentmux` skill so any OpenCode agent can load the workflow automatically:

```bash
./agentmux install-skill
```

You can install to another location if needed:

```bash
./agentmux install-skill --target-dir ~/.agents/skills/agentmux
./agentmux install-skill --force
```

Source locations:

- global install target: `~/.agents/skills/agentmux/SKILL.md`
- repo copy: `skills/agentmux/SKILL.md`

What the skill teaches agents:

- prefer `agentmux` over raw `tmux` for supervised runtimes
- default project managers and workers to `shell`
- use `project-sync`, `worker`, `attach`, `send`, `watch`, `console`, and `web`
- import existing tmux sessions correctly when a runtime already exists

For the full line-by-line command list, see [`documentation.md`](./documentation.md).

## Import

Full import is tmux-first in v1.

If you may want `agentmux` to control a runtime later, start it in tmux first.

To find tmux sessions that `agentmux` is not tracking yet:

```bash
./agentmux discover
```

Example:

```bash
tmux new -s my-oc
opencode -s ses_1f5eb3148ffeCAdtJMBjYIEoJy

./agentmux import \
  --agent imported-opencode \
  --tmux-session my-oc \
  --harness opencode \
  --session-id ses_1f5eb3148ffeCAdtJMBjYIEoJy
```

## Harnesses

- `shell`
- `claude`
- `codex`
- `pi`
- `opencode`
- `custom`

For `custom`, pass `--cmd` and optional repeated `--arg` values.

### Opencode default model

`agentmux` injects a default model for `opencode` sessions:

- default: `ollama-cloud/glm-5.1`
- override for one session: pass `--model provider/model`
- override globally: set `AGENTMUX_OPENCODE_MODEL`

### Opencode session resume

The `opencode` harness supports `--session` to resume an existing OpenCode session:

```bash
./agentmux new --harness opencode --agent foo --session ses_abc123
```

This passes `-s ses_abc123` to the `opencode` binary.

## Projects

Projects are lightweight tags used to group related agents.

- `new` and `import` accept `--project`
- if omitted, the project defaults to the basename of the agent workdir
- `ls`, `watch`, `console`, and `events` accept `--project` to scope the view

Examples:

```bash
./agentmux new --harness shell --agent project-worker --workdir /absolute/path/to/project --project my_project
./agentmux import --agent imported-opencode --tmux-session import-ses-1f5eb3148ffe --harness opencode --session-id ses_1f5eb3148ffeCAdtJMBjYIEoJy --project my_project
./agentmux ls --project my_project
./agentmux watch --project my_project
./agentmux console --project my_project
./agentmux events --project my_project
```

## Web UI

`web` is the browser-based operator surface.

Start it with:

```bash
./agentmux web
./agentmux web --open
./agentmux web --host 127.0.0.1 --port 8421
```

Recommended flow:

1. Run `agentmux web --open`
2. Import or open a project
3. Start the project general agent with the default `shell` harness
4. Open worker terminals or send prompts from the project panel
5. Use the side panel for logs, events, stop, kill, resume, and state updates

## Autonomous explorer projects

An "autonomous explorer" project gives an agent an open-ended goal (e.g. "earn $10 by any means") and lets it self-direct. The manager monitors progress, unblocks when the agent needs human action, and updates the project tracker.

Pattern:

1. Create the project with a manager shell
2. Add workers for each autonomous agent
3. Send the agent its contract as the initial prompt
4. Monitor via `agentmux logs` — intervene only when stuck or needing human steps
5. Kill and delete workers when the project is paused or killed

```bash
# Create project manager
./agentmux project-sync my-project --workdir /absolute/path/to/project --harness shell

# Add autonomous explorer workers
./agentmux worker my-project explorer-1 --workdir /absolute/path/to/repo1 --harness opencode
./agentmux worker my-project explorer-2 --workdir /absolute/path/to/repo2 --harness codex

# Send initial mission
./agentmux send explorer-1 "Read AGENTS.md. Start working toward the goal. Ask the human when you need external steps."
./agentmux send explorer-2 "Read agents.md. Start working toward the goal. Ask the human when you need external steps."

# Monitor
./agentmux watch --project my-project
./agentmux logs explorer-1
```

For the full project-manager and worker command reference, see [`documentation.md`](./documentation.md).

## State

Runtime state is auto-detected heuristically.

Agent state is manual in v1:

- `active`
- `idle`
- `finished`
- `failed`
- `archived`

Local state lives in `.agentmux/agentmux.db`.
