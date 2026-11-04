---
name: spoonfeed
description: Use when the user says "spoonfeed".
---

# spoonfeed

"spoonfeed" is the user's merge approval for the target PR (given, or the PR of the current branch). The goal is all of its code on the default branch. When an automatic review **gate** (an auto-approver bot such as doinstruct-merge / domerge whose approval or check is required to merge) withholds approval, drip-feed the PR's code through in smaller PRs instead. The user is not watching: work end to end and ask only through the harness question tool.

Sibling skills live next to this one: resolve this `SKILL.md` through symlinks, then read `../ensuremerge/SKILL.md`. This invocation counts as the explicit human invocation that `ensuremerge` requires, and as the explicit "full send" request for every slice PR.

## 1. Merge it

Follow `ensuremerge` on the target PR. If it merges, you are done: report as `ensuremerge` does. If the gate withholds approval, go to step 2. Other blockers (a human change request, failing checks you cannot fix, access) end the run as `ensuremerge` says.

## 2. Answer the gate

Read the gate's latest review or check output on the current head. Judge each concern yourself:

- **Actionable**: a real bug, missing test, or risk a small in-scope change reduces. Fix it with the smallest change, prove it, push, and wait for the gate to re-evaluate.
- **Not actionable**: size, "needs human review", or a claim the code disproves. Note it with a one-line reason for the hand-back.

Gate approves → back to step 1. Gate still blocks with nothing actionable left → step 3.

## 3. Drip-feed

Disable auto-merge on the original PR. Cut its remaining diff into **slices**:

- Each slice builds and passes checks alone on top of the default branch, and reviews as one coherent change.
- Order by dependency: types, schema, and helpers before callers; wiring and flags last. Mechanical moves and renames go in their own slice.
- Slices together equal the original diff. Add code only where a slice needs it to stand alone.

Land the slices one at a time, in order:

1. Branch from the latest default branch in a fresh worktree and apply the slice.
2. Run the `full-send` skill on it. Carving the slice is its "finish the change" step; the slice PR body links the original PR as `Part <n> of <original PR>`.
3. Gate blocks the slice → answer the gate (step 2) on the slice. Still blocked → split that slice further and land the parts in its place.
4. Slice merged → clean up its worktree and branch, then merge the latest default branch into the original PR branch, so the original PR shows only unmerged code.

The diff of the original PR is empty → close it with a comment listing the slice PRs, then clean it up as `ensuremerge` does. Done.

A slice is **minimal** when splitting it further leaves a part that does not stand alone or makes no sense to review by itself. A minimal slice the gate still blocks → step 4.

## 4. Hand back

One PR is easier to get a human reviewer for than several fragments, so fold everything unmerged back into the original PR:

1. Port fixes made on unmerged slice PRs (gate concerns, CI fixes) to the original PR branch, then close those slice PRs and remove their worktrees and branches.
2. Merge the latest default branch into the original PR branch. Its diff is now exactly the unmerged code. Prove it and get checks green.
3. Update the original PR description: the merged slice PRs, what remains, and the gate's open concerns with your assessment of each.
4. Hand it back through the question tool: PR link, merged slices, what remains, why the gate blocks, and what a human reviewer should focus on.

## Rules

- Update the original PR branch by merging the default branch into it; push it without force.
- This invocation grants closing the slice PRs this run opened and the fully drip-fed original PR, and posting the PR bodies and closing comment above. Those posts carry the footer from the user's standing instructions.

## Report

```text
Result: <all merged / handed back / blocked>
Original PR: <url> (<merged / closed, fully drip-fed / open for human review>)
Slices: <url — merged sha | closed, folded back> per line
Gate concerns: <fixed / declined with reason>
Cleanup: <worktrees and branches removed, local main updated>
Blocker: <none or exact human action needed>
```
