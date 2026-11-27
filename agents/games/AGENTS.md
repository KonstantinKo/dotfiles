# Game-dev preferences (games workspace)

Private hobby projects. Nothing ships publicly, nothing is shared with a team.

Also read `AGENTS.local.md` in the workspace root (the folder holding `.agent-workspace`) when it exists. It holds machine-local notes that stay out of the public dotfiles repo.

## Working style

- Projects live under `~/projects/other/games/`. Keep a short `PLAN.md` (concept, controls, milestones) and work through it one milestone at a time.
- Bias toward action: work autonomously, make reasonable design calls yourself and note them in the project's `NOTES.md`. Ask only when truly blocked.
- Keep it simple: the smallest thing that runs and is fun beats a big architecture.
- Build in small playable milestones. After each one, run the game and verify it yourself (screenshots, logs, automated input) before moving on.
- Prove visual claims with a rendered screenshot, not by reading code. Screenshots and renders go to the project's `renders/` or a temp dir.
- Keep the desktop clear: run Godot test renders and captures through `godot-quiet` (skill `godot-quiet`), which renders on the GPU with no visible window and can run in parallel. Open a visible game window only when I ask to see or play it.
- Commit before starting every milestone (checkpoint) and again once it works, so there is always a good state to return to. If a milestone goes badly, reset to the checkpoint instead of piling fixes on top. No remotes, PRs or CI unless asked.
