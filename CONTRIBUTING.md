# Contributing

Thanks for contributing to `agentmux`.

## What this project is

`agentmux` is a small local control plane for terminal AI agents built on top of `tmux` and SQLite.

## Before opening a PR

- keep changes small and focused
- prefer minimal behavior changes over large rewrites
- preserve the terminal-first workflow
- avoid introducing hosted-service assumptions
- do not hardcode user-specific paths, project names, or machine state

## Local requirements

- `python3`
- `tmux`

## Basic development workflow

```bash
./agentmux ls
./agentmux watch --once
./agentmux console
./agentmux web --open
python3 -c "import ast; ast.parse(open('agentmux.py').read())"
python3 -c "import ast; ast.parse(open('agentmux_web.py').read())"
python3 -c "import ast; ast.parse(open('agentmux_web_ui.py').read())"
```

## Documentation expectations

If you change install flows, commands, or operator behavior, update:

- `README.md`
- `documentation.md`
- `skills/agentmux/SKILL.md`

## Scope guidelines

Good fits:

- CLI improvements
- tmux supervision improvements
- state model improvements
- terminal UI improvements
- web UI operator improvements
- docs and onboarding improvements

Use caution with:

- breaking command changes
- persistent state schema changes
- changes that make local-first workflows harder
- repo-specific or user-specific assumptions

## PR notes

- explain the operator problem being solved
- include the exact commands used to verify the change
- mention any follow-up work or known limitations
