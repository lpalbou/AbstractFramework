# 1364 — Interrupting a routed turn: stop, cancel or redirect the mind, and keep what was heard

> Package: abstractengine (a local repository, not published)
> Type: task
> Created: 2026-12-02
> Priority: normal
> Labels: live-engine, routing, interruption, state-machine, cancel, memory, not-started

## Summary

PROPOSED. A routed turn (1360) has moments the engine does not have today: the holding line is playing, the mind is
thinking with nothing to say yet, and the front model is speaking the mind's answer while the mind may still be
writing it. In each, the person may speak: to stop, to add a detail, to change the question, or only to say "mm-hm".
This item extends the plan's state-by-action table (`abstractengine/untracked/ARCHITECTURE-2.md`, section 3.2) with
those routed states: the voice stops as it does today (a median of 0.36 s, 2.1 s at the 90th centile), the mind is
cancelled between tokens, what the
person adds is given to the mind so its thinking is redirected rather than thrown away, and what was heard of an
unfinished answer is kept.

## Why

Owner, 2026-12-01: "make sure this can work with multi turn conversations and that we can truly interrupt the model
and change in realtime their thinking and our interactions." And: "[…] if i said stop, it should stop; if i say wait,
what was it again? or give me more precisions about x etc... then we are entering another branch of the dialogue;
it would become a genuine conversation."

For the front model alone, changing its thinking in real time is only stop and restart: its reply is generated
about nine times faster than it is spoken, so three seconds into an answer the whole answer already exists
(`untracked/ARCHITECTURE-2.md:269-274`). A mind that takes seconds to think is the first place where a redirection
can change thinking that is still under way.

## Current code reality (audited 2026-12-02, abstractengine `450803d`)

- **The table as built** (`untracked/REVIEW-5-loop-memory.md`, "The plan's table, cell by cell"): LISTENING,
  SPEAKING, AWAITING_TOOL, INTERRUPTED and REBUILDING rows hold on the scripted backend, with the faults listed there;
  THINKING "not built"; the first-second pause "not met".
- **Stop**: real floor-takings stop the voice at a median of 0.36 s into the person's voice on TEST-2, 2.1 s at the
  90th centile (`docs/decisions.md:57`); in the real loop on generated voices mostly 0.41 to 0.45 s, 1.6 s for the
  same correction in each of three long runs (`untracked/lane2/notes.md`), and 1.06 s once, 1.2 s twice and 1.6 s once
  in the acceptance runs (review 6, "What the nine real runs say", items 2, 6 and 8).
- **Interrupting a tool wait**: the call is closed in the memory with a tool turn saying it was cancelled; the runner
  is told to cancel (`Action::CancelTool`); a result that still arrives becomes a note; asked again, the front model
  answers from it, 3 of 3, one run per generated voice (`untracked/lane7/notes.md`, "Step 3b again";
  `untracked/lane2/notes.md`, "Review 5").
- **Stopping a text model**: `TextModel::write` stops between two tokens (`crates/abstractengine-llama/src/text.rs:245`);
  measured within one token, 8 of 8 (`untracked/lane7/notes.md`, "Round 3").
- **The earlier plan for thinking**: the thinking so far "KEPT in the ledger (folded on screen, saved), DROPPED from
  the speaking model's memory (one note: it was thinking about X and was interrupted), and GIVEN to the next `think`
  call. Not summarised" (`untracked/ARCHITECTURE-2.md:321-324`).
- **What decides what the person wants after a stop** is the turn-taking judgement, which is weak with the small model
  alone (1358) and under measurement with a text judge (1365).

## The table, extended with routed states (proposed)

| State | The person… | The engine does | The front model's memory afterwards | The mind |
|---|---|---|---|---|
| HOLDING (the holding line plays, the mind works) | takes the floor with a new question | stop the line (as SPEAKING) | the line as heard; the person's turn | cancelled; its text kept in the ledger |
| | adds a detail or corrects the question | stop the line | the line as heard; the person's turn | given the addition and its own text so far; continues or restarts, its choice |
| | says "stop" | stop the line; silence | the line as heard; the person's turn | cancelled |
| | "mm-hm", silent | the line plays on | unchanged | unchanged |
| THINKING (nothing playing, the wait sound may play) | any of the above | as HOLDING; the wait sound stops | the person's turn | as HOLDING |
| | silent past the timeout | the front model says it got no answer | that line as its turn | cancelled; the record says so |
| SPEAKING_ROUTED (the answer is spoken; the mind may still write) | takes the floor | stop the voice | the answer's words as heard; the unsaid part pending in the ledger | cancelled if still writing |
| | asks "what did you just say?", "go on" | as for the front model's own reply (round 6 method) | heard words; the rest given only on demand | not asked again |
| | adds a detail | stop; route again with the addition (or answer, if the front model judges it can) | heard words; the person's turn | given the conversation as heard and the addition |
| | "mm-hm" | the voice goes on | unchanged | unchanged |
| any routed state | types a line | as for a spoken line, with no decision on sound | the typed turn | as above |

Every row writes its timeline entry and screen line; no state ends in silence without saying why.

## Scope

### In scope

- The routed states and their rows; the cancel and the redirect of the mind; what is kept of an unfinished answer.

### Out of scope

- The judgement of what the person wants (1365); the seam that carries the cancel (1362).

## Acceptance criteria

- [ ] The table above, revised against the built code, is in the engine's design document, every cell marked as
      built and tested, or not built.
- [ ] For each routed state, a scripted test per row goes red when the row's action is removed.
- [ ] On real weights, the voice stops within the same bound as for the front model's own replies (TEST-2's median
      and 90th centile or better).
- [ ] A redirected mind's answer is about the redirected question in at least 8 of 10 TEST situations, judged by a
      reading or by a judge whose controls pass.
- [ ] After an interrupted routed answer, the memory holds exactly the heard words, checked against a transcription
      of the samples played by a transcriber other than the front model.

## Receipts

- `abstractengine/untracked/ARCHITECTURE-2.md`, sections 3.1 to 3.3.
- `abstractengine/untracked/REVIEW-5-loop-memory.md` (the table, cell by cell).
- `abstractengine/untracked/lane2/notes.md`, `lane7/notes.md`; `crates/abstractengine-llama/src/text.rs`.
