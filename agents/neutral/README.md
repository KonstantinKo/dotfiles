# neutral/ — harness preferences for the neutral homes

`~/.claude-neutral` (`cln`, `bin/claude-neutral`) and `~/.codex-neutral` (`codn`,
`bin/codex-neutral`) are agent homes with no global behaviour. A session there gets its
instructions, skills, commands, MCP servers and permissions only from the workspace folder
it starts in: the nearest folder holding `.agent-workspace` (see `link_workspace` in
`install.sh`, and `agents/games/` for the games workspace).

This folder holds only what the homes need to run:

- `claude/settings.json` — linked as the home's `settings.json`: UI and harness preferences.
  `claudeMdExcludes` skips `.claude/CLAUDE.md`, `.claude/AGENTS.md` and `.claude/rules/` in parent
  folders: Claude reads them up to `/`, which would pull `~/.claude/` (the work instructions) into every
  session under the home folder. Workspaces keep their `CLAUDE.md` at the folder root.
  `syncClaudeAiSkills` and `disableClaudeAiConnectors` keep claude.ai skills and connectors out.
- `codex/config.toml` — seeded once as the home's `config.toml`: the workspace root marker
  (`project_root_markers`), `features.apps = false` (no ChatGPT apps) and harness preferences.
  Codex adds trust entries afterwards.

Never add `AGENTS.md`, `CLAUDE.md`, `skills/`, `commands/`, `prompts/` or MCP servers here,
and keep models, approval and sandbox modes out of these files. Anything placed here
reaches every workspace and breaks the point of the setup. Put it in the workspace's own
folder under `agents/<workspace>/` instead.
