# 1367 — Proof for a routed conversation: acceptance conversations with routed turns, and the lessons written as rules

> Package: abstractengine (a local repository, not published)
> Type: task
> Created: 2026-12-02
> Priority: normal
> Labels: live-engine, acceptance, evaluation-protocol, routing, measurements, not-started

## Summary

PROPOSED. Before routing (1360 to 1364) can be said to work, it needs the same kind of proof the engine's plan wrote
for a conversation that "fully works": scripted conversations with known events and checks that go red when the
thing they check is removed. This item extends the acceptance conversations C1 to C10 of the plan to routed turns,
and writes down, as rules, the lessons of six rounds of measurement in which several good numbers turned out to be
optimistic by construction: a protocol written before measuring; held-out material sharing no phrase, voice or engine
text with the tuning material; baselines in every table; a judge that passes its controls; counts that are readings,
not formulas; and the owner's own recorded sessions as the real test, kept unseen until a method is frozen.

## Why

Owner, 2026-12-01: "make sure this fully works. […] make sure this can work with multi turn conversations and that we
can truly interrupt the model and change in realtime their thinking and our interactions."

The engine's history is the reason for the rules: the first round was measured on generated speech only and failed
on the owner's voice; the second chose its wording on the clips it reported (`docs/decisions.md:532-544`;
`untracked/REVIEW-3-decisions.md`, H3). Review 6 found the same faults in new places: a TEST half sharing phrases with
DEV (H1), a "0 of 48" true by construction (H6), a judge's selection score reported as its accuracy (H8), word counts
presented as readings (H5), and a rig verdict that counts runs rather than conversations (H11).

## Current code reality (audited 2026-12-02, abstractengine `450803d`)

- **The plan's conversations** (`untracked/ARCHITECTURE-2.md:63-141`): C1 plain talk, C2 stop/silence/go on/backchannel/
  noise, C3 "what was that?", C4 correction and change of subject, C5 a detail and pauses in a sentence, C6 a tool, a
  slow tool and a thought (including "a question that needs two steps of reasoning" and "the person redirects before
  the answer: the thinking stops within 0.5 s"), C7 French, C8 the long one, C9 loudspeaker, C10 typed. Checks: K1 to
  K11 mechanical, J judged, O only the owner; each check ships with a negative that must go red (`:39-42`).
- **The rig** (`crates/abstractengine-core/src/sim/`, `crates/abstractengine-cli/src/accept.rs`; `untracked/lane5/notes.md`):
  scenario files in `scenarios/acceptance/`, the judge Qwen3.5-4B. Nine real runs exist (C1 to C4 twice, C5 once,
  one generated voice, seed 1). Review 6, part B: "A green run is not a good conversation"; K4, K5, K7 and K11 can pass
  on nothing; K6 checks the heard mark against the same model's transcription; what it can be trusted for today is
  "C1 (plain talk works) and 'a stop word stops it'" (`untracked/REVIEW-6-decisions-acceptance.md`, "Does the rig's
  verdict mean what it says?").
- **The protocol** (`docs/evaluation-protocol.md`): a hash split (FNV-1a 64, even DEV, odd TEST), one TEST run per
  decision after a freeze recorded with hashes, generated speech never decisive; round 7 adds baselines in every
  table, controls (the question turned round; the engine's words changed alone), and 30 TEST items read by hand
  before the judge's verdict is seen (uncommitted at `450803d`).
- **The owner's sessions**: his first session is DEV (it was used for selection); "the owner's later sessions
  (`untracked/talk-2…`) all TEST, never opened before the freeze" (`docs/evaluation-protocol.md:36-37`). None existed
  when round 4 froze (`docs/decisions.md:515`).

## The routed conversations (proposed additions)

- **C11 Routed question**: a question the front model answers wrongly alone (two-step arithmetic, measured wrong one
  time in three, `untracked/lane7/notes.md`); events: the route is taken; the holding line is heard within the owner's
  delay; the answer is right (J); the memory holds the answer as heard (K7).
- **C12 Routed, then interrupted**: during the holding line, a correction of the question; during the spoken answer,
  "what did you just say?" then "go on"; then a new subject; events per 1364's table.
- **C13 Not routed**: plain questions the front model answers well; events: no route is taken (the "always route"
  baseline must fail this one), first sound as in C1.
- Each event with its K or J check and its negative, as the plan requires.

## The lessons, as rules (proposed for the engine's protocol)

1. A protocol section is written, with its criteria in a person's terms, before the first run it governs.
2. TEST material shares no phrase, no voice and no engine text with tuning material; a text question is held out by
   its text, not by the voice that says it.
3. Every table carries its baselines (today's method, a plain clock, a simple length rule, "never" and "always").
4. A judge's count is believed only where its controls pass; a judge is chosen on one table and tested on another.
5. Counts by formula are reported as counts, never as readings; a reading is a person's, on items chosen by a rule.
6. A number by construction (a detector that cannot fire) is not reported as a result.
7. The owner's own recorded sessions are the real test: labelled, unseen until a method is frozen, run once,
   reported apart, and never quoted outside his own files.

## Scope

### In scope

- The routed conversations, their checks and negatives; the rules above, proposed for `docs/evaluation-protocol.md`.

### Out of scope

- Running anything; building routing.

## Acceptance criteria

- [ ] C11 to C13 exist as scenario files with every event's check, and every check goes red with its object removed.
- [ ] The seven rules are in the engine's protocol, and each later round states how it meets them.
- [ ] A rig verdict for a routed conversation counts conversations by the plan's rule (3 voices, 5 seeds, 14 of 15
      for K, 12 of 15 for J), and keeps rig faults apart from engine faults.
- [ ] At least one recorded session of the owner's, made after the method's freeze, is labelled and run once.

## Receipts

- `abstractengine/untracked/ARCHITECTURE-2.md`, section 1; `abstractengine/docs/evaluation-protocol.md`.
- `abstractengine/untracked/REVIEW-3-decisions.md` (H3 to H6), `REVIEW-6-decisions-acceptance.md` (H1, H5 to H11).
- `abstractengine/untracked/lane5/notes.md`; `abstractengine/scenarios/acceptance/`.
