# 1369 — Live engine: the owner's choices that the routed conversation waits for

> Package: abstractframework (operator decision)
> Type: task
> Created: 2026-12-02
> Priority: normal
> Labels: live-engine, decision-gate, routing, models, memory, licences, not-started

## Summary

OPERATOR DECISION GATE (never assignable): the choices in this item are the owner's, and the other items of the track
wait for them. Each is stated with what it changes, why it is asked now, and a recommended default that he may
accept or replace: which model is the local mind by default; whether the judge and the mind may stay loaded beside
the front model; the hold before a reply; what is said or played while the mind thinks; the licences of the weights
involved; and the conditions under which building routing would start at all. No choice here is made by an agent.

## Why

Owner, 2026-12-02: "[…] route the question to a higher-end model (locally, that would be the qwen flash next, but of
course, this should be customizable)" and "do not implement it, but create proposed $backlog items on this." The
measurements that would inform several of these choices were still running (1363, 1365); the gate keeps building from
starting on enthusiasm before they are in, which is what happened to the first engine proposal of 2026-11-30 (root
item [1357](../universal-engine/1357_universal_engine_gate_pilot_and_drop_conditions.md)).

## Current code reality (audited 2026-12-02, abstractengine `450803d`)

The facts each choice rests on are under the choice. Memory figures are from this Mac (Apple M5 Max) under other
sessions' load; they are single runs.

## The choices

**1. The local mind by default.**
- What it changes: the model a routed question goes to when nothing else is configured (1362).
- Why now: every measurement of the mind's time, memory and quality needs a named model.
- Facts: the owner named it "the qwen flash next"; no file of that name was identified in the engine's notes. Text
  models measured as writers so far: Qwen3.5-4B and LFM3-1.7B (`untracked/lane7/notes.md`, "Round 3"); a 35B model
  file of 21 GB is listed there as on disk, unmeasured.
- Recommended default: none until he names the exact model and size; measurements meanwhile use Qwen3.5-4B, named as
  a stand-in in every table.

**2. Models kept loaded beside the front model.**
- What it changes: the first answer of a routed turn (a model loaded on demand adds its load time) against the
  memory held for the whole conversation.
- Why now: the judge of 1365 and any local mind are second and third models in one process.
- Facts: the front model alone, peak resident 2.75 GB (`untracked/lane7/notes.md`); with a 32,768-position memory
  3.06 GB at load (`untracked/lane1/notes.md`, 22:20); front model and Qwen3.5-4B as judge, maximum resident 5.9 GB
  (`untracked/round7/notes.md`, 11:46). The plan's earlier question: "may a second small text model (LFM3-1.7B,
  about 1.1 GB) stay loaded beside the speaking one" (`untracked/ARCHITECTURE-2.md:543-545`).
- Recommended default: the judge stays loaded only if round 7 shows it beats its baselines on TEST; the mind loads on
  first use and stays loaded for the conversation, its memory shown on screen.

**3. The hold before a reply.**
- What it changes: how soon a reply is heard, and how many thinking pauses are answered early.
- Why now: with the small model alone the hold, not the model, decides most early answers (review 6, H4).
- Facts: 0.6 s (today) answers half of long read pauses early; 1.0 s answers 4 of 72 early and every reply 0.4 s
  later (`docs/decisions.md:81-89`). Review 6's caveat: of the 39 read pauses longer than the hold, 36 are answered
  at 0.6 s; on a meeting's thinking pauses (median 2.1 s) a hold of 1.0 s changes nothing (19 of 22 with the model,
  22 of 22 by a clock), and the owner's own pauses are, in the reviewer's reading, of that second kind.
- Recommended default: keep 0.6 s until round 7 (1365) reports; then decide with its tables.

**4. What is said or played while the mind thinks.**
- What it changes: the first sound of a routed turn (1361).
- Why now: the owner gave the example "give me a few seconds to think about it"; the tool version of the question
  ("a soft sound (default), a few spoken words, or nothing?", `untracked/ARCHITECTURE-2.md:543`) is still open.
- Facts: a soft two-note cue every 1.6 s exists for tools (`crates/abstractengine-audio/src/cue.rs`); nothing is
  spoken before a tool call today (`untracked/lane7/notes.md`, steps 3a and 3c).
- Recommended default: for a routed turn, a few words said by the front model, then the cue if the wait goes on; for
  tools, the cue as today.

**5. The licences of the weights.**
- What it changes: what the framework may download, recommend or ship by default.
- Why now: a routed design puts two or three sets of weights under one feature.
- Facts: LFM3 (front model) is under the LFM Open License v1.0: "commercial use only for organisations under US$10M
  annual revenue. The engine ships no weights." (`docs/DESIGN.md:178-179`); Qwen3.5-4B is Apache-2.0
  (`docs/evaluation-protocol.md`, "Round 7"). The mind's licence depends on choice 1.
- Recommended default: the engine keeps shipping no weights; the user downloads each model under its own licence,
  and the app names the licence before the first download.

**6. The conditions to start building routing at all.**
- What it changes: whether any item of this track moves to `planned/`.
- Why now: the first measurements are under way and the reviews have shown how a good first number can mislead.
- Recommended conditions (all): the writer measurement of 1363 and the judge measurement of 1365 have a frozen TEST
  result each, with their baselines; the mind's time to its first sentence is measured on this Mac (1362); and at
  least one recorded session of the owner's, made after the freeze, has been labelled and evaluated once (1367).

## Scope

### In scope

- The six choices, their facts, the recommended defaults, and the record of his rulings.

### Out of scope

- Making any of the choices on his behalf; building anything.

## Acceptance criteria

- [ ] The owner has ruled on each of the six choices, or accepted the recommended default, and the ruling is recorded
      here with its date in his words.
- [ ] Each later item that depends on a choice cites the ruling, and no item of the track is promoted to `planned/`
      before choice 6 is met or explicitly waived by him.

## Receipts

- `abstractengine/docs/DESIGN.md:178-179`; `docs/decisions.md:79-128`; `docs/evaluation-protocol.md` ("Round 7").
- `abstractengine/untracked/REVIEW-6-decisions-acceptance.md` (H4); `untracked/ARCHITECTURE-2.md` (section 7).
- `abstractengine/untracked/lane1/notes.md`, `lane7/notes.md`, `round7/notes.md`.
