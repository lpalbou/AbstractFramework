# 1360 — The routing decision: the front model judges whether a turn needs a stronger mind

> Package: abstractengine (a local repository, not published)
> Type: task
> Created: 2026-12-02
> Priority: normal
> Labels: live-engine, routing, decision, measurements, evaluation-protocol, not-started

## Summary

PROPOSED. In the owner's proposal the front model (the small model that hears and speaks) decides, turn by turn,
whether it can answer itself or whether the question needs more intelligence than it has, in which case it says so
and hands the question to a stronger model (the MIND of 1359). That decision is a judgement about language, so by the
owner's rule it is made by a model, never by matching words or by a timer. This item states what the decision is,
the two ways the front model could make it, what evidence exists today, how it would be measured (held-out material,
and the baselines "never route" and "always route"), and the risks on both sides.

## Why

Owner, 2026-12-02: "THEN, maybe lfm3 can be uses for general undertanding and routing in those dialogue, and if it
needs better intelligence, to explain that it needs to think about it eg \"give me a few seconds to think about it\",
and then route the question to a higher-end model (locally, that would be the qwen flash next, but of course, this
should be customizable). that way the general understanding, speaking, interruption would still be extremely fast,
but if we geneuinely ask hard questions, another model would be requested to help and its answer routed back to
lfm3 ?"

On the front model, 2026-12-01: "it is surprisingly excellent, nearly on par with qwen 3.5 9b." Whether
that holds for the question of whether it knows a subject well enough to answer has not been measured; this item is where it would be.

## Current code reality (audited 2026-12-02, abstractengine `450803d`)

- **No routing exists.** The loop has no MIND role (1359); every reply is the front model's.
- **Two ways the front model can already express a choice:**
  1. a forced choice on a copy of its memory (`Backend::decide_tool`, `crates/abstractengine-core/src/backend.rs:298`),
     the mechanism of every turn-taking question: on this Mac 34 to 45 ms for a question on words
     (`untracked/round7/notes.md`, 11:46, a smoke run) and 53 to 167 ms for the end-of-turn question on sound
     (`untracked/lane1/bench.md`, `decide_tool` column);
  2. a tool call it chooses to make, as the plan proposed for "thinking as a tool": "The model, not the engine,
     decides when a question needs thought" (`untracked/ARCHITECTURE-2.md:314-325`). In `Auto` mode it calls tools
     from speech: weather 7 of 7, timer 3 of 3 (`untracked/lane7/notes.md`). Caveats from the same notes: a call is
     known only at the END of a reply segment, and the first segment wrote only the call, with no speech before it.
- **What the front model gets right alone** (`untracked/lane7/notes.md`, "Thinking, the conversation model alone",
  15 spoken questions in three system voices, one run each): one-step logic 15 of 15; date comparisons 11 of 13
  answered right (2 left unanswered by the end-of-turn question); two-step sums 10 of 15, the same two questions
  wrong in two voices, each wrong answer stated with confidence ("ten apples in total ... eight left"). First sound
  605 to 807 ms in every answered case.
- **What a stronger writer does on the same 15 questions, given as text** (in progress, `untracked/lane7/notes.md`,
  "Round 3"; results under `untracked/lane7/w/`): Qwen3.5-4B, thinking off, asked for one to three spoken sentences:
  13 of 15, first sentence p50 148 ms; LFM3-1.7B with thinking on: 15 of 15, first sentence p50 1,546 ms (630 to 8,475 ms);
  Qwen3.5-4B with thinking on: 0 of 8 answered within 2,500 tokens. Not frozen, not held out: a direction only.
- **After an interruption** the front model's replies are sensible about two times in three at best (1358); whether
  routing those turns would help is part of the question.

## The decision, as proposed

At the end of the person's turn, before the reply starts, the front model is asked (or chooses through a call):
answer now, or route. A route starts the holding line (1361) and the mind (1362). The decision must cost less than
the hold already spent (0.6 s, `speaking.play_after_quiet_ms`), so that answering now loses no time.

## How it would be measured (under `abstractengine/docs/evaluation-protocol.md`)

- Material: spoken questions of three kinds (answerable by the front model; needing a second step; needing
  knowledge it lacks), with replies after interruptions, written by someone other than the tuner, split by a hash,
  TEST run once after a freeze.
- Per question: right or wrong (by a reading or a judge that passes its controls), time to first sound, time to the
  answer.
- Baselines in every table: "never route" (today) and "always route" (every turn to the mind). A routing decision is
  worth keeping only if it is right more often than "never route" and faster than "always route".

## Risks

- Routing too often costs the speed that is the point of the front model: every routed turn adds the mind's time.
- Routing too rarely gives wrong answers said with confidence, which a person cannot tell from right ones.
- A question asked of the front model about its own competence may follow the wording of the question rather than
  the content, as its turn-taking questions did (`docs/decisions.md:170-196`): the controls of the protocol (the
  question turned round) apply.

## Scope

### In scope

- The decision's definition, its two possible forms, and its measurement against the two baselines.

### Out of scope

- What is said while waiting (1361), how the mind is reached (1362), how its answer is spoken (1363).
- Any rule that routes on words, length, or a timer: forbidden by the owner's rule.

## Acceptance criteria

- [ ] A protocol section for routing is written before any routing run, naming its material, split and criteria.
- [ ] On TEST, the routing decision is right more often than "never route" and adds less median time than "always
      route"; or the document says in one line that it does not.
- [ ] The decision's control (the question turned round, or the call removed from the offered tools) passes.
- [ ] Every routed and unrouted turn in a run records the decision, its probability and its time.

## Receipts

- `abstractengine/untracked/lane7/notes.md` (thinking questions; "Round 3" writer runs, in progress);
  `untracked/lane7/questions.tsv`; `untracked/lane7/w/`.
- `abstractengine/untracked/ARCHITECTURE-2.md:311-326` (thinking as a tool).
- `abstractengine/docs/evaluation-protocol.md` (the rules every measurement follows).
