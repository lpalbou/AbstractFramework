# 1361 — What the person hears while a stronger model works: the holding line, the wait sound, and when

> Package: abstractengine (a local repository, not published)
> Type: task
> Created: 2026-12-02
> Priority: low
> Labels: live-engine, routing, waiting, speech, interruption, owner-choice, not-started

## Summary

PROPOSED. When a turn is routed to the mind (1360), the person waits for an answer that may take several seconds.
The owner gives the example of what the front model would say: "give me a few seconds to think about it". This item
covers what the person hears during that wait: a holding line said by the front model in its own voice, the soft wait
sound that already exists for slow tools, how soon after the end of the question something is heard, what is said if
the wait is long, and that all of it stays interruptible like any reply. The choice between a soft sound, a few
words, or nothing was already listed for the owner in the plan, for tools, with no answer on record; it is his (1369).

## Why

Owner, 2026-12-02: "[…] if it needs better intelligence, to explain that it needs to think about it eg \"give me a
few seconds to think about it\", and then route the question to a higher-end model […]". And on the point of the
whole design: "that way the general understanding, speaking, interruption would still be extremely fast […]".

A silent wait of several seconds after a question reads as a failure; a holding line said every time reads as a tic.
The plan of 2026-12-01 already listed, among the questions only the owner can answer, the tool version: "While a tool
or the thinking model works for more than 0.7 s: a soft sound (default), a few spoken words, or nothing?"
(`abstractengine/untracked/ARCHITECTURE-2.md:543-545`).

## Current code reality (audited 2026-12-02, abstractengine `450803d`)

- **The wait sound exists, for tools.** A two-note chime (C5 then G5, 0.45 s, quiet) is played every 1.6 s while the
  loop waits for a tool and nothing else plays (`crates/abstractengine-audio/src/cue.rs:13-39`;
  `crates/abstractengine-audio/src/live.rs:205`); it goes through the same output so the echo path knows it, and is
  counted apart from the engine's speech so "what was heard" is not falsified; `--no-wait-sound` turns it off
  (`untracked/lane6/notes.md`, "Item 4"). Known cost: a cue under way when the result arrives delays the answer's
  first sound by up to 0.45 s.
- **When the wait is said.** `tools.wait_after_ms` (700 ms) writes `ToolWaiting` in the record; `tools.timeout_ms`
  (20,000 ms) closes the call and the model is told (`crates/abstractengine-core/src/settings/tools.rs:14-23`;
  `untracked/lane2/notes.md`, "Round 2").
- **Nothing is spoken before a tool call today.** In `Auto` mode the model's first segment wrote only the call, with
  no speech before it, in every measured run; nothing is heard between the call and the result except the cue
  (`untracked/lane7/notes.md`, steps 3a and 3c).
- **Interrupting a wait works on generated voices.** "Never mind" during a slow tool closes the call; the late result
  is kept as a note and used when the person asks again, 3 of 3 runs, one per generated voice
  (`untracked/lane7/notes.md`, "Step 3b again").
- **The front model's voice is fast to start**: first audible frame 97 to 278 ms after a reply starts, at every
  memory level measured up to 36,207 positions (`untracked/lane1/bench.md`, "first audible ms").

## Proposed

- The holding line is said by the front model, in its own voice, as a short reply of its own: it knows the question
  and can say what it is thinking about. Whether it is written by the model each time or chosen from a few lines in
  the prompt file is to be measured (a fixed line is a pattern, not a judgement, and repeats).
- Timing: the line starts as soon as the route is decided, at the time a normal reply would start; if the mind's
  first sentence is ready before the line ends, the line finishes its sentence and the answer follows.
- A long wait: after a delay to be set by the owner, one short further line ("still thinking") or the cue; after the
  timeout, the front model says it could not get an answer and offers to try again.
- Interruption: the line and the cue are replies like any other: the person can stop them, redirect, or ask
  something else (1364).
- The record: the line, its start, and the mind's wait are each timeline entries.

## Scope

### In scope

- What is heard from the route decision to the mind's first sentence; its timing settings as flags or files.

### Out of scope

- The words of the mind's answer (1363). Interrupting the mind itself (1364).

## Acceptance criteria

- [ ] The owner has chosen among a soft sound, a few words, or nothing, and the delays (1369).
- [ ] In an acceptance conversation with a routed question, something is heard within the delay he chose after the
      end of the question, in at least 9 runs in 10, and its K check goes red when the line is removed.
- [ ] The holding line never falsifies "what was heard" of the answer that follows (the heard mark is checked on the
      answer alone).
- [ ] Stopping the holding line stops the wait sound too, and the record says whether the mind was cancelled or kept.

## Receipts

- `abstractengine/crates/abstractengine-audio/src/cue.rs`, `live.rs`; `crates/abstractengine-core/src/settings/tools.rs`.
- `abstractengine/untracked/ARCHITECTURE-2.md:538-545` (the owner's open questions).
- `abstractengine/untracked/lane6/notes.md` (item 4), `lane7/notes.md` (steps 3a to 3c).
