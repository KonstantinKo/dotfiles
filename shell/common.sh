# Shared environment for Bash and Zsh. Machine choices and secrets stay local.
[ -n "${BASH_VERSION:-}${ZSH_VERSION:-}" ] || return 0
[ -z "${DOTFILES_SHELL_LOADED:-}" ] || return 0
DOTFILES_SHELL_LOADED=1
[ ! -r "$HOME/.config/dotfiles/machine.sh" ] || . "$HOME/.config/dotfiles/machine.sh"
DOTFILES_PROJECTS_ROOT="${DOTFILES_PROJECTS_ROOT:-$HOME/projects}"
export DOTFILES_PROJECTS_ROOT
export PATH="$HOME/.local/bin:$HOME/.bun/bin:$HOME/.cargo/bin:$PATH"
[ ! -r "$HOME/.cargo/env" ] || . "$HOME/.cargo/env"
[ ! -r "$HOME/.atuin/bin/env" ] || . "$HOME/.atuin/bin/env"
dotfiles_workspace() { case ",${DOTFILES_WORKSPACES:-}," in *",$1,"*) return 0 ;; *) return 1 ;; esac; }
# Neutral homes: instructions, skills and MCP servers come from the workspace folder.
if dotfiles_workspace neutral; then
  alias cln='claude-neutral'
  alias codn='codex-neutral'
fi
if dotfiles_workspace work; then
  export CLAUDE_PLUGIN_DATA="$HOME/.local/state/dsa"
  alias cla='claude --dangerously-load-development-channels=plugin:dsa@dsa-local'
  alias clax='CLAUDE_CONFIG_DIR=$HOME/.claude-di claude --dangerously-load-development-channels=plugin:dsa@dsa-local'
  alias codx='CODEX_HOME=$HOME/.codex-di codex'
fi
