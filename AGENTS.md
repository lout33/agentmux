# AGENTS.md

This file is the repo-local operating brief for agents working inside `agentmux`.

## Project state

- project: `agentmux`
- status: MVP, preparing for open-source production use
- shape: local-first terminal agent control plane built on `tmux` and SQLite
- command: `agentmux`
- operator surfaces:
  - CLI
  - global OpenCode skill
  - local web UI

## What this repo is

`agentmux` supervises durable terminal agent runtimes.

Core model:

- `tmux` is the runtime substrate
- `agentmux` is the supervision layer
- one agent is one durable worker identity
- one runtime is the current tmux-backed terminal session for that agent

## Current defaults

- prefer `shell` harness for project managers and project workers
- use `opencode` harness only when the user explicitly wants an OpenCode runtime inside the managed session
- if a runtime already exists in tmux, prefer `agentmux import` over creating a new session
- if runtime state is unclear, verify with `show`, `logs`, `watch`, or `attach`

## Install surfaces

CLI:

```bash
./agentmux install
```

Global skill:

```bash
./agentmux install-skill
```

Web UI:

```bash
agentmux web --open
```

After installing or updating the skill, restart OpenCode.

## Important commands

```bash
./agentmux ls
./agentmux show <agent>
./agentmux logs <agent>
./agentmux attach <agent>
./agentmux send <agent> "<text>"
./agentmux stop <agent>
./agentmux kill <agent>
./agentmux resume <agent>
./agentmux delete <agent> --force
./agentmux events --session <agent>
./agentmux watch
./agentmux console
./agentmux web --open
```

Project manager and worker defaults:

```bash
./agentmux project-sync <project> --workdir <repo-path> --harness shell
./agentmux worker <project> <agent-name> --workdir <repo-path> --harness shell
```

## Files that matter

- `agentmux.py`: main CLI, runtime model, install flows, command parser
- `agentmux_web.py`: local HTTP API for the web dashboard
- `agentmux_web_ui.py`: browser UI renderer and interactions
- `README.md`: public-facing overview and install flow
- `documentation.md`: line-by-line command reference
- `skills/agentmux/SKILL.md`: repo copy of the `agentmux` skill
- `CONTROL_PLANE.template.md`: generic template for operator control-plane usage

## Public repo rules

- do not add hardcoded personal paths
- do not add user-specific machine state
- prefer generic examples like `/absolute/path/to/project`
- keep docs aligned with shipped behavior
- keep install flows one-command where possible
- preserve the local-first workflow
- avoid hosted-service assumptions unless explicitly added as a feature

## Documentation update rule

If behavior changes, update the matching docs in the same change:

- `README.md`
- `documentation.md`
- `skills/agentmux/SKILL.md`
- `AGENTS.md`

## Verification baseline

```bash
python3 -c "import ast; ast.parse(open('agentmux.py').read())"
python3 -c "import ast; ast.parse(open('agentmux_web.py').read())"
python3 -c "import ast; ast.parse(open('agentmux_web_ui.py').read())"
python3 agentmux.py install-skill --help
./agentmux watch --once
```

## Agent behavior in this repo

- read existing docs before changing operator-facing behavior
- prefer small changes over structural rewrites
- preserve current MVP behavior unless there is a clear reason not to
- do not assume unrelated dirty files are safe to remove
- if you change install, skill, or web flows, update docs immediately
