# ADR 0055: No Worktrees; One Branch at a Time, Always From Updated Main; Coredoc on Every Commit

Status: Accepted — operator ruling 2026-12-30 ("banish worktree as i see work being lost due to
that. i want all branches to start from main, main to always be up to date before creating a
branch").

## Context

Agent sessions (Claude and others) work concurrently across the framework's repositories. Two
habits have cost real work:

1. **Git worktrees.** A worktree is a second checkout with its own HEAD. Work committed or left
   uncommitted in a worktree is invisible from the primary checkout; when the session that created
   it ends, nobody re-enters the worktree and the work is lost. Agent harnesses make this worse by
   offering worktree isolation for subagents, which multiplies hidden checkouts. The operator has
   observed work being lost this way.
2. **Branches cut from stale or stacked bases.** A branch created from an out-of-date `main`, or
   from another unmerged branch, merges back with conflicts or silently resurrects code that
   `main` has since replaced. Two long-lived branches from one session guarantee one of them
   rebases onto a moved target.

Separately, commits have landed with documentation, CHANGELOG, version and `llms*` files
describing the previous state of the code, so the published docs lie until someone notices.

## Decision

For every repository in this workspace, and every agent session working in them:

1. **Worktrees are banned.** No `git worktree add`, ever. Agent harness worktree isolation
   (e.g. the Agent tool's `isolation: "worktree"`) is banned the same way. All work happens in
   the repository's one checkout.
2. **Main is updated before work and before any branch.** `git checkout main && git pull`
   precedes starting work and precedes creating any branch. Every branch starts from up-to-date
   `main` — never from another branch.
3. **One live branch per session.** Small changes commit directly on `main`. A long feature MAY
   live on a branch, but a session holds at most one: that branch must be merged back into `main`
   before the session that created it creates another. No stacked branches, no two feature
   branches alive at once.
4. **Every merge/commit runs the `coredoc` skill first**, so documentation, CHANGELOG, version
   and `llms*` files describe the code being committed, not the code before it.

## Consequences

- Parallel feature isolation by worktree is gone; parallelism happens by sequencing work or by
  separate repositories, not by hidden checkouts. This is the point: no checkout exists that a
  session can forget.
- A session that wants a second feature branch must first land (or explicitly abandon, on the
  record) its first. Long-running experiments therefore either merge in slices or stay local as
  a single branch.
- `git pull` before branching means a branch never starts behind; conflicts surface at merge-back
  only for work done while the branch lived, never for staleness it was born with.
- Every commit carries its doc delta, so docs/CHANGELOG/version/llms* never describe a state the
  repository is no longer in.

## Enforcement

- This ADR is quoted in agent briefs and standing instructions (the operator's global agent
  rules file carries the same rule verbatim). A reviewer who sees `git worktree` in a transcript
  or a script sends the change back.
- A pull request or merge whose commit does not include the coredoc delta (docs, CHANGELOG,
  version, llms* consistent with the change) is sent back.
- Repository scripts and skills must not create worktrees; `grep -rn "worktree" scripts/ skills/`
  finding a creation site is a defect.

## Validation

- `git worktree list` in any repository shows exactly one entry (the checkout itself).
- `git branch --list` in any repository shows at most one unmerged feature branch per active
  session, and `git log main..<branch>` for a second branch from the same session is empty
  because no such branch exists.
- Spot-check: for a sampled commit, the CHANGELOG/version/docs in that commit describe the code
  in that commit.

## Related

- ADR 0050 (CI passes locally before any push) — the other half of the merge discipline.
- The `coredoc` skill — the documentation pass rule 4 mandates.
- Operator's standing rules file (`~/.claude/CLAUDE.md`), which carries this rule for all
  sessions and projects.
