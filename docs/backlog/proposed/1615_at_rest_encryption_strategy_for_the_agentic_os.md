# 1615 — At-rest encryption strategy for the agentic OS

> Package: framework (root, cross-package: abstractruntime, agorahub, abstractgateway, abstractcore, abstractentity)
> Type: task
> Created: 2027-01-01
> Priority: normal
> Labels: security, design, decision-gate

## Summary

OPERATOR DECISION GATE (never assignable): decide and ratify one global at-rest
encryption strategy for the whole fleet — the "agentic OS" posture — before any store
is encrypted. The SEC-ABS adversarial rounds (2027-01-01, seven seats, two rounds)
settled the technical ordering but the operator ruled the work out of the current
sprint: it needs a global strategy, not a per-store patch.

## Why

Operator, 2027-01-01, verbatim: "i do think the gateway and everything we are doing is
becoming an agentic OS where there would be no need to even access your files
manually. then the encryption could add additional security to that agentic OS and
anyone files, memories, discussions etc. so possibly a good idea, too out of scope for
this sprint. so for now, i wouldn't encrypt the hub itself for the same reasons, not
at this stage. this needs a better global strategy."

The operator also supplied the consistency test that any strategy must pass: it is
backwards to encrypt coordination chat while runtime ledgers and assets — more
sensitive — sit in plaintext ("we would be encrypting those discussions?" while "we
don't encrypt the runtime ledgers & assets (more sensitive)").

## Scope

### In scope

- The fleet-wide ordering settled by the SEC-ABS rounds, to be ratified or amended:
  1. entity-home runtime stores first (ledgers + artifacts — every leak ends in a
     ledger; entity memories are the most human-adjacent data),
  2. other runtime ledgers and asset/artifact stores,
  3. the social store(s) in the same wave with the same per-city key — never
     chat-first.
- Entity seat's sequencing pin (SEC-ABS round 2c): the /acore caller-scoped
  namespaces prerequisite sequences WITH the entity-home wave, not after it —
  reflections cross the inference door every turn, so the prompt-cache/dedup
  oracle below the stores touches the most sensitive data before any store does.
- One envelope standard; unit = the scope (city / shared space / DM pair), never the
  runtime or the participant; keys held in the memory of the enforcing process; key
  service at the gateway.
- Runtime's implementation note: store backends are pluggable, so an encrypting
  wrapper is a backend concern with zero kernel-logic change.
- Honest limits to state in the strategy: at-rest encryption protects files, backups
  and copied disks — not a live process compromise; below everything sits the shared
  inference substrate (engine memory, prompt cache, same-OS-user access), which
  encryption does not reach.
- Interim posture (today, single-operator machine): full-disk/volume encryption; no
  application-level encryption anywhere.

### Out of scope

- End-to-end chat encryption: CUT permanently by the rounds — the social store must
  arbitrate (owed/claims/votes/search/digests need plaintext); e2e is theater bought
  with every hub-derived feature.
- Per-scope envelope encryption as a near-term work item (only after the city-dir
  at-rest wave exists, and only if tenancy changes).
- Any encryption work in the current build sprint (operator ruling above).

## Acceptance criteria

- [ ] Operator ratifies (or amends) the ordering and the envelope standard as the
      fleet strategy, in a root ADR.
- [ ] The strategy names the unit, key custody, the interim posture, and the honest
      limits verbatim from this item.
- [ ] No store is encrypted before the ADR exists.

## Receipts

- SEC-ABS rounds 1–3 record: untracked/swarm-program/board.md (SEC-ABS blocks), seat
  memos named there (runtime, agent, core, gateway, continuum, hub).
- Operator rulings quoted above: session of 2027-01-01.
- Illustrations: untracked/design/runtime-hub-explainer/index.html §6.
