# dotfiles

Shared configuration for macOS and Linux. Edit the repo, commit and push, then pull and rerun the installer on each machine. Agent auth, sessions, secrets, Git identity, and workspace choices stay machine-local.

## Layout

- `.zshenv` `.zshrc` `.bashrc` `.profile` `.gitconfig` — shell & git (`.npmrc` stays machine-local, token only)
- `dotconfig/nvim` → `~/.config/nvim`
- `agents/` — everything AI-agent related, one folder per destination (see `agents/README.md`):
  `shared/` (all homes), `work/` (day-job homes), `work/di/` (company account only),
  `work/<tool>/` (one harness), `neutral/` (`~/.codex-neutral`, `~/.claude-neutral`: auth and harness
  preferences only), `games/` (the games workspace folder, `~/projects/other/games`). Each holds `skills/`,
  `commands/` or `prompts/`, `agents/`, and tool config.
- `agents/video/` — general video skills; `agents/video/backlot/` is the optional Backlot studio (see `agents/video/backlot/ARCHITECTURE.md`), linked into `~/projects/video/backlot/` with CLI `backlot`
- `projects/` — private instructions and skills for specific project repos, symlinked into place
- `iterm2_profile/Default.json` — iTerm2 default profile export

## Install and update

On omini (Bash/Omarchy), after cloning to `~/dotfiles`:

```bash
cd ~/dotfiles
./install.sh --workspaces games,creative,video,personal --projects-root "$HOME/projects"
exec bash -l
```

`work` installs company homes, skills, MCP settings, and the work Git email.
`neutral` installs the neutral Codex/Claude homes; `games` implies `neutral`, installs the games
workspace folder; `creative` adds Blender
skills to games/video; `video` adds video and Backlot project tooling; `personal` adds
private vault instructions. Choose any comma-separated combination. New Linux homes
default to `neutral,games,creative,video,personal`; macOS defaults to all six.
Use an explicit `--workspaces` value when enrolling a machine.

The installer saves choices in `~/.config/dotfiles/machine.sh`, outside Git. `make` or
`./install.sh` reuses them after a pull. CLI options override explicit `DOTFILES_WORKSPACES`,
`DOTFILES_PROJECTS_ROOT`, and `DOTFILES_EXCLUDE_SKILLS` environment variables, which override
saved values. To change choices, rerun with `--workspaces`.
`--exclude-skills skill-name,another-skill` persists individual skill exclusions; pass
an empty string to clear exclusions. `--projects-root` is case-sensitive and may point
to an existing migration symlink. Both machines can use `~/projects`; an alternative
such as `~/Projects` is supported by the launcher and Backlot config resolution.

```bash
git pull --ff-only
./install.sh
# No network/vendor downloads (uncached third-party skills are skipped):
./install.sh --offline
```

Conflicts are backed up under `~/.dotfiles-backup/<timestamp>-<pid>/`. Existing Bash,
profile, and Zsh environment files receive a loader for shared shell functions;
Omarchy startup configuration is retained. Auth/session files are never installed or
copied. Codex configs are seeded once, then remain machine-local. Changing workspace
choices retires only recorded managed symlinks; old seeded configs, auth, local skills, and backups remain available for explicit cleanup. Stop old
agent sessions when changing a profile. Skill moves/deletions are applied on reinstall.

Set a personal Git identity on omini (the shared `.gitconfig` has no company identity):

```bash
git config --file ~/.config/dotfiles/git.local user.name 'Konstantin Koss'
git config --file ~/.config/dotfiles/git.local user.email 'YOUR PERSONAL EMAIL'
```

The previous global Git config is backed up if it conflicts; restore any additional
machine-specific settings in `git.local`. `.npmrc` remains local and is never linked.

### Linux prerequisites and credentials

The installer itself needs Bash, Git, and standard Unix tools. Agent tooling additionally
uses Node/npm (`npx`), `uv`/`uvx`, `jq`, and the desired Claude/Codex CLIs. Backlot
uses Python 3.12 through `uv`, FFmpeg, and its locked Python dependencies (`uv sync --project
agents/video/backlot`). Install Blender and Godot through the OS package manager. The
background Blender MCP is a separate opt-in install:

```bash
./agents/video/mcp/install-blender.sh
```

Blender resolves from `BLENDER_EXECUTABLE`, then `blender` on PATH, then the macOS app.
Godot resolves from `GODOT_QUIET_BIN`/`GODOT_BIN`, `godot`/`godot4` on PATH, then the macOS
app. `godot-quiet` retains the macOS GPU shim; Linux uses headless Godot with a coreutils
`timeout` watchdog. Use normal `godot` for visible/GPU editor work on Linux. Unity MCPs
require a separately installed Unity editor and project bridge.

Log in separately to each agent provider (`codn login`, `cln` → `/login`) and GitHub (`gh auth login`) as needed. Never copy account auth files.
MCP executables rely on `~/.local/bin` being in the launching application's PATH; the
shared Bash/Zsh loader adds it. Restart GUI agent apps after updating their environment.
Higgsfield uses its own OAuth login. API credentials are optional until using the relevant
provider; no secret values belong in this repo.

For fal.ai, prefer a one-session `FAL_KEY` environment variable or a private machine-local
file. Create it without putting the key into shell history:

```bash
mkdir -p ~/.config/dotfiles/secrets
(umask 077; read -r -s -p 'fal.ai API key: ' fal_key; printf '\n';
 printf '%s' "$fal_key" > ~/.config/dotfiles/secrets/fal-key)
```

The fal MCP and Backlot launcher read `FAL_KEY`, then `FAL_KEY_FILE` (defaults to the file
above, mode 600/400 required), then their existing macOS Keychain item. Games use
`fal.ai (codg)` / `$USER`; Backlot uses `fal-api` / `FAL_KEY`. Existing Mac Keychain enrollment
continues to work. Company tokens and npm package credentials are unnecessary on omini.

### Antigravity

Append `antigravity` to the machine's workspace list and rerun `./install.sh --workspaces`
with that list. To include it on Omini, use `games,creative,video,personal,antigravity`.
This seeds Swarm and the Unity MCP in `~/.gemini/config/`, preserving existing files.
The Unity MCP uses `uvx` from PATH and expects `mcpforunityserver==10.2.0` in the local
uv cache and a running Unity bridge. On Omarchy, install the CLI with
`mise install antigravity-cli` and start it with `agy`. The desktop app and CLI are
also available from [Google](https://antigravity.google/download). Herdr users can
register the session hook with `herdr integration install antigravity-cli`.

If T3 Code has created `~/.t3/userdata/settings.json`, Python 3 seeds Swarm in the default
Antigravity profile. Keep the T3 backend stopped throughout the install to also register the
provider. With T3 running, add Antigravity under **Settings → Providers**. Use that
panel to install the managed runtime and sign in separately on each machine. T3 Code
uses a private Antigravity profile with its own MCPs and credentials.

### Verification

```bash
python3 -m unittest discover -s tests -v
uv run --project agents/video/backlot pytest -q agents/video/backlot/tests
```

Installer tests use disposable homes and `--offline`, preserving the actual home.

## Two accounts per tool

Claude Code and Codex each run from two config homes so both accounts stay logged in
side by side (`CLAUDE_HOMES` / `CODEX_HOMES` in `install.sh`):

| | labs account (default) | company account (Linear/Slack MCPs) |
|---|---|---|
| Claude | `~/.claude` → `cla` | `~/.claude-di` → `clax` |
| Codex | `~/.codex` → `codex` | `~/.codex-di` → `codx` |

Shared into every home by `make`: `CLAUDE.md`/`AGENTS.md`, `settings.json`, `statusline.sh`,
skills. Per home: auth, `.claude.json` (MCP servers, project trust), plugins, sessions,
Codex `config.toml` (seeded once from `agents/work/codex/config.di.toml`).

New Claude home: log in once (`clax` → `/login`), then
`agents/work/claude/bootstrap-home.sh ~/.claude-di` installs the plugin set and copies user-scope
MCP servers. New Codex home: switch the chatgpt.com browser session to that account first, then `codx login`.
Never `codex logout` (revokes that account's tokens everywhere) and never copy `auth.json`.
In T3 Code, add a second Claude/Codex provider instance with the `CLAUDE_CONFIG_DIR` /
`CODEX_HOME` path field (not "Shadow home", which shares `config.toml`).

### Neutral homes and workspace folders

`~/.codex-neutral` (`codn`) and `~/.claude-neutral` (`cln`) hold auth, sessions and harness
preferences only: `agents/neutral/claude/settings.json` is linked, `agents/neutral/codex/config.toml`
is seeded once. They have no global AGENTS.md/CLAUDE.md, skills, commands or MCP servers.
`install.sh` moves the old `~/.codex-games` / `~/.claude-games` over (auth and sessions stay) and
drops their instruction, skill, prompt and MCP links. Log in once with `codn login` and `cln` → `/login`.
Everything else comes from the folder the session starts in.

A workspace folder is marked with an empty `.agent-workspace` file. `link_workspace <src> <root>` in
`install.sh` links `<src>/AGENTS.md`, `CLAUDE.md`, `claude/settings.json` → `.claude/settings.json`,
`claude/mcp.json` → `.mcp.json` and `codex/config.toml` → `.codex/config.toml` into the root, and
trusts the root in Codex. Skills are linked into `<root>/.agents/skills` (Codex) and
`<root>/.claude/skills` (Claude). Everything in the root is a symlink into dotfiles.

The games workspace is `<projects root>/other/games` (`~/projects/other/games`), sourced from
`agents/games/`: `AGENTS.md` (also linked as `CLAUDE.md`), `claude/{settings.json,mcp.json}`,
`codex/config.toml` (MCPs plus yolo `approval_policy = "never"` / `sandbox_mode = "danger-full-access"`),
`bin/fal-mcp-codg`, own `skills/` (`game-loop`, `asset-pipeline`, `concept-to-reality`) and `vendor.txt` (Unity-Technologies/skills: unity-cli, ui,
ui-uitk, physics, navigation, audio, shader graph, URP, package management). It gets shared, games,
creative and vendor skills; work skills never reach it. MCP servers in `claude/mcp.json`: blender,
context7, godot, unity_coplay and fal. Machine-local notes go in `~/projects/other/games/AGENTS.local.md`, which is not in
this public repo. The Blender MCP needs Blender running with the "MCP for Blender" add-on server started
(`uvx blender-mcp==<version> install-addon` installs the matching add-on). Each Unity/Godot MCP connects
once its editor is open with the add-on.

`cln` runs `bin/claude-neutral` (sets `CLAUDE_CONFIG_DIR`; below a workspace root it adds
`--add-dir <root>` and `--settings <root>/.claude/settings.json`, and Claude itself walks up for
CLAUDE.md and `.mcp.json`). `codn` runs `bin/codex-neutral` (sets `CODEX_HOME`; the neutral config sets
`project_root_markers = [".agent-workspace"]`, so the workspace AGENTS.md, `.agents/skills` and
`.codex/config.toml` apply in nested git repos; in repos outside a workspace the project root is then the
cwd). `shell/common.sh` defines both aliases when the `neutral` workspace is selected.
The `game-loop` skill triggers on game-building requests, or explicitly via
`$game-loop`. Yolo mode lives in the games workspace config and applies to private game projects only.

The local fal.ai asset MCP reads an environment/file key (above), or the macOS Keychain item
`fal.ai (codg)`; add or rotate it with `security add-generic-password -U -a "$USER" -s "fal.ai (codg)" -w`
(the trailing `-w` prompts without putting the secret in shell history).
New Unity projects use the machine-local custom template `com.konstantin.template.codg-urp`
(`~/Unity user templates/`, made with `unity templates create --keep-project-settings` from an
upgraded URP project plus `agents/games/skills/game-loop/unity/McpBridgeAutoStart.cs`); it avoids the
URP material-upgrade dialog and starts the MCP bridge on open.
Local audio for the agent: `game-sfx` / `game-music` in `~/.local/bin` (models under
`~/.local/share/game-audio`, see its README).

`agents/work/claude/bootstrap-home.sh ~/.claude-neutral --settings agents/neutral/claude/settings.json --plugins-only`
installs the plugin set. In T3 Code the provider instances `codex_games` and `claude_games` keep their
ids, show as "neutral" and use `homePath` `~/.codex-neutral` / `~/.claude-neutral` in
`~/.t3/userdata/settings.json`; the Claude one uses `binaryPath: ~/.local/bin/claude-neutral` and no
`launchArgs`.

To add another workspace, create `agents/<name>/` with the same layout and add
`link_workspace "$A/<name>" <root>` plus its skill links to `install.sh`.

Secrets never go in this repo.

## Optional Linux work profiles

On an owner-managed Linux worker, clone this repository to `~/dotfiles` and run:

```sh
cd ~/dotfiles
./install-work-linux.sh --launchers
export PATH="$HOME/.local/bin:$PATH"
```

This installs only company Claude and Codex profiles (`~/.claude-di`, `~/.codex-di`),
shared/work instructions and commands. Skill precedence is shared → work → company →
harness. `_archive` is excluded. Keep the checkout in place: the profiles use symlinks.
The generic cloud runtime and colleagues do not need this private repository or installer.

Omit `--launchers` if T3 launches the CLIs directly; set its provider home paths to those
company directories. Optional `clax` and `codx` are executable scripts, so noninteractive
shells can use them by absolute path without sourcing shell startup files. The CLIs must
already be installed on `PATH`. Existing launchers are preserved.

The installer seeds only empty portable settings and leaves existing settings, config and
authentication untouched. It does not install packages, change shell/Git configuration,
copy credentials, enable permission bypasses, configure MCPs, or install personal/game
profiles. Conflicting instruction/skill links and files are backed up under
`~/.dotfiles-backup/work-linux.*`; symlinked profile/container directories are rejected.
Re-running updates links and removes dangling skill links owned by this checkout.

Sign into each company profile separately, with or without the optional launchers:

```sh
CLAUDE_CONFIG_DIR="$HOME/.claude-di" claude auth login
CODEX_HOME="$HOME/.codex-di" codex login
```

Check
CLI authentication independently from MCP readiness: MCP servers, their OAuth sessions,
plugins and skill-specific external tools need their own Linux-compatible setup. Do not
copy the macOS configs or auth files. For GitHub HTTPS credentials, `gh` must be on `PATH`
and authenticated; an optional repository-local helper can be added with
`git -C /path/to/repo config --local --add credential.https://github.com.helper '!gh auth git-credential'`
after checking that repository's existing helpers. No global helper is changed.

Run the isolated installer checks with `bash tests/install-work-linux.sh`.
