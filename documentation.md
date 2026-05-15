# agentmux command reference

This file is the plain command-by-command reference for `agentmux`.

## CLI

### install

```bash
./agentmux install
./agentmux install --bin-dir /usr/local/bin
./agentmux install --force
```

### requirements

```bash
python3 --version
tmux -V
```

### create agents

```bash
./agentmux new --harness shell --agent demo
./agentmux new --harness shell --agent demo --prompt "echo hello"
./agentmux new --harness opencode --agent demo
./agentmux new --harness opencode --agent demo --model openrouter/z-ai/glm-5.1
./agentmux new --harness opencode --agent demo --session ses_abc123
./agentmux new --harness custom --agent demo --cmd python3 --arg -m --arg http.server
```

### opencode harness flags

The `opencode` harness supports extra flags on `new`:

- `--model provider/model` — sets the model passed to `opencode --model`
- `--session ses_xxx` — resumes an existing OpenCode session by passing `-s ses_xxx` to the `opencode` binary

These flags only apply to the `opencode` harness. For other harnesses they are ignored.

### import existing tmux sessions

```bash
./agentmux discover
./agentmux import --agent my-agent --tmux-session my-session --harness shell
./agentmux import --agent imported-opencode --tmux-session my-oc --harness opencode --session-id ses_abc123
```

### list and inspect

```bash
./agentmux ls
./agentmux ls --project agentmux
./agentmux show demo
./agentmux logs demo
./agentmux logs demo --lines 120
./agentmux events --session demo
./agentmux events --project agentmux
./agentmux events --limit 50
```

### send and attach

```bash
./agentmux send demo "pwd"
./agentmux send demo "continue"
./agentmux send demo "echo hello" --no-enter
./agentmux attach demo
```

### stop, kill, resume, delete

```bash
./agentmux stop demo
./agentmux kill demo
./agentmux resume demo
./agentmux resume demo --prompt "continue"
./agentmux resume demo --cmd "opencode -s ses_abc123"
./agentmux delete demo
./agentmux delete demo --force
```

### manual agent state

```bash
./agentmux state demo active
./agentmux state demo idle
./agentmux state demo finished
./agentmux state demo failed
./agentmux state demo archived
```

### project manager and workers

```bash
./agentmux project-sync agentmux --workdir /absolute/path/to/agentmux --harness shell
./agentmux project-sync agentmux --workdir /absolute/path/to/agentmux --harness opencode
./agentmux project-sync agentmux --workdir /absolute/path/to/agentmux --json
./agentmux worker agentmux researcher --workdir /absolute/path/to/agentmux --harness shell
./agentmux worker agentmux reviewer --workdir /absolute/path/to/agentmux --harness shell --prompt "inspect the repo and report issues"
./agentmux worker agentmux builder --workdir /absolute/path/to/agentmux --harness opencode --model openrouter/z-ai/glm-5.1
```

### autonomous explorer projects

An "autonomous explorer" project gives an agent an open-ended goal and lets it self-direct. The manager monitors progress, unblocks when the agent needs human action, and updates the project tracker.

```bash
# Create project manager
./agentmux project-sync my-project --workdir /absolute/path/to/project --harness shell

# Add autonomous explorer workers
./agentmux worker my-project explorer-1 --workdir /absolute/path/to/repo1 --harness opencode
./agentmux worker my-project explorer-2 --workdir /absolute/path/to/repo2 --harness codex --prompt "Read agents.md and start working"

# Send initial mission
./agentmux send explorer-1 "Read AGENTS.md. Start working toward the goal. Ask the human when you need external steps."

# Monitor
./agentmux watch --project my-project
./agentmux logs explorer-1
./agentmux logs explorer-2
```

Workflow:
1. Create the project with `project-sync`
2. Add workers with `worker`
3. Send each worker its contract/mission as the initial prompt
4. Monitor via `logs` and `watch` — intervene only when stuck or needing human action
5. Kill and delete workers when the project is paused or killed

### watch and console

```bash
./agentmux watch
./agentmux watch --project agentmux
./agentmux watch --session demo
./agentmux watch --lines 20
./agentmux watch --event-lines 10
./agentmux watch --once
./agentmux console
./agentmux console --project agentmux
./agentmux console --session demo
```

### adapters

```bash
./agentmux adapters
```

### environment variables

```bash
AGENTMUX_HOME=/some/path ./agentmux ls
AGENTMUX_OPENCODE_MODEL=openrouter/z-ai/glm-5.1 ./agentmux new --harness opencode --agent demo
AGENTMUX_INSTALL_DIR=/usr/local/bin ./agentmux install
```

## Skill

### skill install

```bash
./agentmux install-skill
./agentmux install-skill --target-dir ~/.agents/skills/agentmux
./agentmux install-skill --force
```

### notes

- global skill target: `~/.agents/skills/agentmux/SKILL.md`
- repo skill source: `skills/agentmux/SKILL.md`
- restart OpenCode after updating the global skill

## Web

### web ui

```bash
./agentmux web
./agentmux web --open
./agentmux web --host 127.0.0.1 --port 8421
```

### recommended defaults

```bash
./agentmux project-sync myproj --workdir /absolute/path/to/myproj --harness shell
./agentmux worker myproj researcher --workdir /absolute/path/to/myproj --harness shell
./agentmux web --open
```

## Notes

- prefer `shell` for project managers and workers unless the user explicitly wants `opencode`
- use `import` when a runtime already exists in `tmux`
- restart OpenCode after updating the global skill
