# ADR 0057: Refresh Every Repository Before Working On It

Status: Accepted — operator ruling 2026-12-30 ("do a git pull and resolve the conflicts. make it
an ADR ... to ALWAYS check / refresh a repo before working on it").

## Context

The workspace holds a dozen sibling checkouts under one root, worked on concurrently by agent
sessions and released independently. ADR 0055 already requires `git pull` on `main` before work
and before any branch, but on 2026-12-30 an audit found the rule honored only in the repo a
session was committing to, never in the repos it merely read, pinned, or depended on:

- `abstractruntime`'s checkout sat on `main` at 0.24.0 / Dec 4 — eighteen commits and three
  published releases (0.25, 0.26, 0.27) behind its own origin — while carrying uncommitted
  in-flight work that had bumped the version to an 0.24.1 origin had long since passed.
- `abstractassistant` was diverged: two finished local commits ahead of an origin that had moved
  thirteen commits (a published 0.21.0) without them.
- `abstractvision` sat on a local-only feature branch while its `main` lagged origin by thirteen
  commits — and held a dirty git worktree, which ADR 0055 bans outright.

A stale checkout is not a passive defect. A session that reads it quotes superseded code to other
seats, pins versions that are not the published ones, writes changelog entries into release
sections that already shipped, and — worst — starts new work whose merge-back manufactures exactly
the conflicts seen in this audit (six conflicted files in `abstractruntime` alone).

## Decision

Before working on any repository — working means reading it to answer a question, citing its
code to another seat, pinning its version, or changing anything in it — a session first checks
and refreshes that checkout:

1. **Fetch first, always.** `git fetch origin` (or a `git pull` on a clean, non-diverged
   checkout) precedes the first read or write of a repository in a session. "I only needed one
   file" is not an exemption: a stale file misinforms exactly as well as a stale branch.
2. **Reconcile what the fetch reveals, immediately, in this order:**
   - *Behind only, clean tree:* fast-forward (`git pull`).
   - *Behind, dirty tree:* commit the in-flight work first — exactly one commit named
     `checkpoint` — then `git pull --no-rebase` and resolve the conflicts. Never stash around a
     divergence and never discard the dirty work.
   - *Diverged (ahead and behind):* `git pull --no-rebase`, resolve, and leave the merge commit
     on the branch. Finished local work is then pushed; visibly mid-flight work (a checkpoint of
     someone's half-done edits) is left for its owning seat to push, and said out loud.
   - *On a feature branch:* do not switch it away. Refresh `main` without touching the worktree
     (`git fetch origin main:main`) and report the branch's unmerged state; merging a feature
     branch is its owner's decision (ADR 0055 rule 3).
3. **Published versions win version conflicts.** When a local unreleased bump collides with a
   version origin has published, the published version is the truth; the local work's changelog
   entries move under `[Unreleased]` above the released sections. A checkout never claims a
   version the registry does not have (coredoc release rule) — and never claims one it invented
   below what the registry already has.
4. **A conflict is resolved, not parked.** A pull that stops on conflicts is finished in the same
   sitting; a checkout left with conflict markers is worse than a stale one.

## Consequences

- Session startup costs one fetch per repository touched. That is the price of never quoting,
  pinning, or building on code that origin has replaced.
- A seat may find its uncommitted work checkpoint-committed and merged by another session that
  needed the repo current. The commit is named `checkpoint`, loses nothing, and is strictly
  better than the alternative (that work colliding with origin later, or being overwritten).
- Divergence surfaces at the moment it is cheapest to resolve — before new work piles onto a
  stale base — instead of at merge-back.

## Enforcement

- This ADR is quoted in agent briefs and standing instructions; the operator's global rules file
  and session memory carry the same rule. A transcript that shows a session reading or editing a
  repository before fetching it is sent back.
- A report that cites another repository's code without a fetch in the same session is treated as
  unverified (the SEAMS rule: read the live artifact).

## Validation

- `git status -sb` in every repository a session touched shows no `behind` at the end of the
  session, no conflict markers in the tree, and divergence only in the form of unpushed finished
  work whose owner is named in the session's report.
- Spot-check: `git -C <repo> log --oneline origin/main..main` on a sampled checkout lists only
  commits the owning seat can account for.

## Related

- [ADR 0055](0055-no-worktrees-one-branch-from-updated-main.md) — the branch topology rules this
  ADR extends from "the repo you commit in" to "every repo you touch"; its worktree ban is what
  the abstractvision finding re-violated.
- [ADR 0056](0056-configuration-is-flags-and-settings-env-vars-are-credentials.md) — sibling
  operator ruling from the same day; both exist because a rule stated in chat was not durable.
