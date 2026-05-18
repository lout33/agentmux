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

## Autonomous explorer projects

An "autonomous explorer" project gives an agent an open-ended goal and lets it self-direct. The manager monitors progress, unblocks when the agent needs human action, and updates the project tracker.

Pattern:

1. Create the agentmux project with a manager shell
2. Add one worker per repo (opencode or codex harness)
3. Send the agent its contract (usually in AGENTS.md) as the initial prompt
4. Monitor via `agentmux logs <worker>` — the agent reports state, you unblock external steps
5. Update the project tracker when status changes
6. Kill and delete workers when the project is paused or killed

Example (vm-auto-man project):

```bash
# Create manager
./agentmux project-sync vm-auto-man --workdir /home/lout --harness shell

# Add workers
./agentmux worker vm-auto-man codex-goal-lab --workdir /home/lout/codex-goal-lab --harness opencode
./agentmux worker vm-auto-man opencode-lab-goals --workdir /home/lout/opencode-lab-goals --harness opencode

# Kick off
./agentmux send codex-goal-lab "Read agents.md. It has your contract and success condition. Start working toward the goal. Ask the human when you need external steps."
./agentmux send opencode-lab-goals "Read AGENTS.md. It has your contract and success condition. Start working toward the goal. Ask the human when you need external steps."

# Monitor
./agentmux logs codex-goal-lab
./agentmux watch
```

## Files that matter

- `agentmux.py`: main CLI, runtime model, install flows, command parser
- `agentmux_web.py`: local HTTP API for the web dashboard
- `agentmux_web_ui.py`: browser UI renderer and interactions
- `README.md`: public-facing overview and install flow
- `documentation.md`: line-by-line command reference
- `skills/agentmux/SKILL.md`: repo copy of the `agentmux` skill
- `CONTROL_PLANE.md`: local operator control-plane usage (gitignored, not in repo)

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
