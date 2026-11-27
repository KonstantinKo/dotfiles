---
name: omini
description: Work on omini over SSH while keeping this agent session and model.
disable-model-invocation: true
---

# Omini

Manual only: use when the user explicitly invokes `/omini` (or `$omini`).
Keep reasoning and token usage in this session; perform task edits, builds, tests,
and compute on omini, including CPU work, unless the user requests otherwise.
Local transport, viewing artifacts, and backups are fine.

## Connect and locate the work

Connect through the SSH host `omini` (a Tailscale peer); the machine's SSH config or Tailscale MagicDNS supplies address and account.
Start with a bounded connection and verify the returned host and account:

```sh
ssh -o BatchMode=yes -o ConnectTimeout=10 omini 'hostname; id -un; pwd'
```

Confirm the endpoint against available Tailscale peer information if identity is
unclear; investigate a mismatch before writing. If Tailscale SSH asks for an
additional authentication check, give the user its login URL and resume after
they authenticate. Never request or copy passwords, tokens, or private keys.

Read the remote `~/.agents/AGENTS.md` when present and the applicable project
instructions. Discover the actual repository and case-sensitive paths on omini;
Mac paths and local tool availability do not establish remote paths or tools.
Inspect transferred state, Git status, worktrees, active jobs, and available
thread handoffs before choosing where to work. Reuse the intended task checkout
when identified; otherwise prepare an isolated branch/worktree according to the
project instructions. Preserve other agents' modifications and running work.
Compare existing transferred files before copying anything over them; never use
blanket overwrite or `rsync --delete` as a substitute for reconciliation.

SSH does not rebind the current T3 thread's workspace. Set an explicit remote
working directory in each command and label local versus remote paths in reports.
Give any delegated worker the same host, remote checkout, ownership boundaries,
and task scope; local edit tools still act on the local machine.

Host facts: `/tmp` is a nearly full RAM tmpfs that a reboot wipes, so durable
scratch goes under `~/scratch/<task>/`. Tailscale SSH in `check` mode requests
browser approval and stalls background commands; hand the user the login URL once,
batched with any other question. Failing to connect from the Mac means
"unreachable from here", not "down"; the user can check on omini with
`tailscale status` and `tailscale ping`. Omini runs its own T3 instance: its
threads cannot receive messages from the Mac's T3. Read them read-only from
`~/.t3/userdata/statev2.sqlite`; for game workers, the repo skill
`.agents/skills/supervise-workers` has export helpers.

## Run and verify

Use the remote project's established build, test, and execution wrappers. Before
resource-heavy work, check active owners and the project's coordination rules.
For the game (Edenic Roots, `~/Projects/other/games/edenic-roots`), GPU work goes
through its queue, `core/capture/gpu_queue.py` (lease `~/.cache/edenic-roots/gpu.lock`);
see the repo's AGENTS.md. The older `/tmp/fourth-cup-gpu.lock`, still taken by
`godot-quiet-gpu` and legacy scripts, is invisible to that queue. Other projects use
their own resource coordination rules; no lease is required for ordinary CPU commands.
Verify recorded ownership and live processes before treating any lease as stale.
Release your lease promptly after confirmed process exit, never while cleanup is
uncertain or merely because an output file appeared.

For long jobs, create a task-owned run directory under the remote home directory.
Record the command, working directory, source commit and relevant input hashes,
logs, owned PID/process group, and actual native exit status. Use an existing
durable job runner or a tracked background process so SSH disconnects do not lose
the job or its result. Keep polling bounded and report meaningful progress.

Verify the actual result on omini, then copy artifacts locally for inspection as
needed. For visual work, inspect real renders against the requested references.
Check both native and wrapper exits: screenshots or other outputs do not prove
successful completion when the process timed out or hung. Preserve failed-run
evidence, diagnose, and choose an explicit bounded retry only when justified;
never loop until a passing attempt hides earlier failures.

Stop or clean up only processes and files demonstrably owned by this task. Avoid
system-wide process killing. A stalled shared host is a coordination problem,
not permission to reboot, reset a driver, alter BIOS settings, or stop other jobs.
Before a separately authorized reboot, coordinate with affected work and check
`systemctl --user is-enabled t3code-autostart.service` and
`systemctl --user is-active t3code-autostart.service`. These checks establish the
service state, not reboot permission or proof that every job will resume.

## Preserve and hand off

Keep source, useful artifacts, and recovery records in durable remote storage;
use `/tmp` only for disposable intermediates. Save meaningful checkpoints and
task-scoped off-machine backups before risky operations, without copying secrets
or entire unrelated environments. Temporary files may be removed once their
required evidence and outputs are preserved and verified.

Leave a concise checkpoint with the remote host and checkout, branch/commit,
uncommitted changes, active job/lease ownership, results and failure logs,
artifact locations, and next action. Update any task dashboard already in use.
Report what was actually verified and distinguish unresolved host reliability
questions from confirmed task failures or fixes.
