# agents/ — one folder per destination

The folder an item lives in says where `make` links it. Nothing else decides.

| Folder | Reaches |
|---|---|
| `shared/` | every agent home and workspace folder |
| `work/` | day-job homes: `~/.claude`, `~/.claude-di`, `~/.codex`, `~/.codex-di`, Cursor |
| `work/di/` | company-account homes only: `~/.claude-di`, `~/.codex-di` |
| `work/claude/`, `work/codex/`, `work/cursor/` | that one harness |
| `neutral/` | `~/.codex-neutral`, `~/.claude-neutral`: harness preferences only (linked `claude/settings.json`, seeded `codex/config.toml`); no instructions, skills or MCPs |
| `games/` | games workspace folder `~/projects/other/games` (marked by `.agent-workspace`; AGENTS.md, CLAUDE.md, skills, MCP and project configs linked in), plus OpenCode (`~/.config/opencode`) |
| `creative/` | Blender skill linked into the games workspace and video projects |
| `video/` | general skills for projects under `~/projects/video/`; `video/backlot/` holds the optional Backlot workflow, linked only under `~/projects/video/backlot/`. No agent home. |

Inside a folder the kind is by name: `skills/<name>/SKILL.md`, `commands/*.md` (Claude, Cursor
slash commands), `prompts/*.md` (Codex custom prompts, also linked as Claude and OpenCode
commands in OpenCode only; Claude and Codex use the skills of the same name), plus per-tool config files.

- `AGENTS.md` holds shared global preferences and is linked at `~/.agents/AGENTS.md`;
  `CLAUDE.md` imports it for broad use. `work/AGENTS.md` loads those preferences and adds
  work-only skill rules in the work homes. `work/CLAUDE.md` imports both files for Claude.
  `games/AGENTS.md` and `games/CLAUDE.md` are linked into the games workspace folder instead of a
  home; `games/CLAUDE.md` adds the Codex→Claude model-name mapping (Astra → Fable, Luna → Sonnet,
  anything else → Opus).
- `work/skills/_archive/` keeps retired skills tracked but unlinked.
- `games/vendor.txt` lists third-party skills (`<owner/repo> <path>`); `make` shallow-clones the
  repo into `~/.cache/dotfiles/vendor/` and links the listed folders. Update with
  `git -C ~/.cache/dotfiles/vendor/<owner>-<repo> pull`.

Cross-reading to keep in mind: Cursor also scans `~/.claude/skills` and `~/.codex/skills`, so
everything in `work/skills` is visible to it too. OpenCode scans `~/.claude/skills` as well and
has no switch for it, so `make` writes `~/.config/opencode/opencode.json` with a skill
allow-list of what is linked into `~/.config/opencode/skills`. `~/.agents/skills` is
deliberately not used, because Codex scans it from every home and the neutral homes must not see
work skills. Skills are linked per home instead, and into `<root>/.agents/skills` and
`<root>/.claude/skills` for a workspace folder. `install.sh`'s `link_workspace <src> <root>` links
`<src>/AGENTS.md`, `CLAUDE.md`, `claude/settings.json`, `claude/mcp.json` and `codex/config.toml` into
a root marked with `.agent-workspace`. To add a workspace, create `agents/<name>/` with that layout and
add `link_workspace "$A/<name>" <root>` plus skill links to `install.sh`.
`games/opencode/opencode.jsonc` is the OpenCode config: OpenCode Go models and the same MCP
servers. `games/AGENTS.md` ends with a `## Models` section naming Codex model tiers; `make`
writes OpenCode's `AGENTS.md` with that section replaced by `games/opencode/MODELS.md`. Keep
`## Models` the last section.

Keep bodies harness-neutral. Only put an adapter in a per-tool folder when that harness needs a
different format.

The work `html-communication` skill overrides the shared version in `~/.claude`, `~/.codex`
and Cursor, and publishes through `artifacts.doinstruct.tools` (Backstage Artifacts, `artifact` CLI).
The company-account homes (`~/.claude-di`, `~/.codex-di`) get no local copy: they load
`html-artifacts` from the doinstruct Skills library over the backstage MCP server.
The games workspace retains the shared publishing workflow. Same-name skills are linked in
scope order: shared, work, then company-account or harness-specific overrides.

Standalone experiments live under `~/projects/video/labs/`; Backlot productions live under
`~/projects/video/backlot/`. Run `make` after adding a Git-backed video project to link
the general skills into its `.agents/skills/` and `.claude/skills/`. Backlot projects also
receive the Backlot skills. Both harnesses use the same signed-in `higgsfield` CLI account.
