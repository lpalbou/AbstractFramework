# 1358 — Where the live engine stands on 2026-12-02: what was built, what holds, what the small model alone cannot do

> Package: abstractengine (a local repository, not published); abstractframework (the record)
> Type: task
> Created: 2026-12-02
> Priority: normal
> Labels: live-engine, record, speech, interruption, turn-taking, measurements, not-started

## Summary

PROPOSED, a record kept as the memory of this track. AbstractEngine is a Rust program, local and never published
(`abstractengine/`, commit `450803d`), that holds a live spoken conversation with one model that hears and speaks with
one set of weights (LFM3-Omni-2B, through llama.cpp linked from Rust). Between 2026-12-01 and 2026-12-02 it was built
in lanes by several workers and reviewed adversarially six times. This item states what exists, what was measured and
holds, and what six rounds of measurement and six reviews established does NOT work with the small model alone. The
later items of the track cite it instead of restating it. Nothing here is a plan.

## Why

The owner's goal, 2026-12-01: "'live speech' for me would be more listening + speaking at the same time, and with a
'smart listening' that would use the llm intelligence to understand if it should interrupt to correct or participate,
or if i have indeed finished and i am awaiting for a response? a smarter discussion system that would be realtime
listening and generation." And: "make sure this fully works. […] make sure this can work with multi turn
conversations and that we can truly interrupt the model and change in realtime their thinking and our
interactions."

His reading on 2026-12-02, after being told the state below: "provided it already works like that (even imperfect),
that's fantastic due to the speed." A record that separates what holds from what does not is what lets the next
step (1359 to 1369) be judged on evidence, not on the impression of one session.

## Current code reality (audited 2026-12-02, abstractengine `450803d`)

**What was built** (all in `abstractengine/crates/`):

- **Hearing while speaking.** The microphone stays open while the engine speaks; sound over its voice lowers it and
  the model is asked whether this is an interruption (`docs/DESIGN.md:112-128`; `abstractengine-core/src/conversation/listen.rs`).
- **Stop.** The backend stops between two pieces (llama.cpp: 26 ms, `docs/DESIGN.md:39`); what was heard is
  committed about 10 ms after the flush (`untracked/ARCHITECTURE-2.md:272-274`).
- **Knowing what was heard.** The output counts the samples really played; the heard words come from the model's
  transcription of that sound, bounded by the share played (`docs/DESIGN.md:133-146`). Review 5 found the cut one or
  two words too far in 4 of 6 real stops (`untracked/REVIEW-5-loop-memory.md`, H1); after the fix none of the 6
  claims an unheard word, three are 1 to 3 words short (`untracked/lane2/notes.md`, "Review 5"). In the later real
  runs review 6 read, one stop of two in C2 still claimed one word beyond what was played (review 6, "What the nine
  real runs say", item 5). Caveat: the rig checks the mark against the same model's transcription
  (`untracked/REVIEW-6-decisions-acceptance.md`, H9).
- **A ledger of the conversation**, independent of the model's memory (`conversation/ledger.rs`, `ledger.jsonl`).
- **Memory rebuilt from words.** Sound costs 16.6 positions per second of talk; as words 27 % of that; a fact from turn
  2 was answered right at every level up to 36,207 positions (`untracked/lane1/bench.md`): one conversation and one
  fact, asked by a typed question that names it; quality is not shown (`untracked/REVIEW-5-loop-memory.md`, M10). Old
  turns become words in slices at a quiet moment (`conversation/memory.rs`).
- **Tools.** Crate `abstractengine-tools` (tool files, schema check, a runner with cancel, `runner.rs:123-207`).
- **The terminal app** `abstractengine-talk`: typed lines, a gauge, a wait sound for tools (`untracked/lane6/notes.md`).
- **The system echo canceller and a self-test** (Apple's voice-processing unit, `abstractengine-audio/src/vpio.rs`,
  `selftest.rs`): run on files only; no run on a device is on record (`untracked/REVIEW-4-audio.md`, "What remains
  unprovable without his device").
- **An acceptance rig**: scenario conversations C1 to C10, mechanical checks K1 to K11 and judged checks J
  (`abstractengine-core/src/sim/`, `untracked/lane5/notes.md`).

**Measured, and holds** (generated system voices unless said; each a small number of runs):

- **Speed to first sound**: 745 ms from the last word to the first sound on file devices, one run (mic 41 + pause
  250 + deciding 57 + hold 128 + start 269 ms, `untracked/lane6/notes.md`, 23:40); 506 to 762 ms in a replay of a
  recorded session (`untracked/ARCHITECTURE-2.md:11-13`).
- **Stops**: real floor-takings of a meeting on new voices stopped 21 of 24, 17 of them within 1.5 s (the protocol's
  bar of 9 in 10, C2.1, is not met), median 0.36 s into the voice, 2.1 s at the 90th centile
  (`docs/decisions.md:56-57`, 8 real acts: review 6's caveat). One-word stops: 48 of 48 on two voices new to every
  set, by the two interruption questions asked at the pause (review 6, "The probe"; the question asked before them
  does not hear "Quiet." and "No." as words in those voices); the reported "55 of 60 on TEST" is not held out
  (review 6, H1).
- **A 23-minute conversation with a rebuild**: 75 generated questions, 1,391 s, one rebuild at 1,120.8 s from 60 % to
  17 % in 2,709 ms in 40 slices, replies normal after it, first sound 601 to 1,376 ms, median about 680 ms; 17
  answers were first written as text only and asked again in speech (`untracked/lane2/notes.md`, 03:40; a worker's
  note, read by no review). After that rebuild a tool was not called again; fixed by writing past calls in
  the model's own form, checked at the backend 5 of 5 (`untracked/lane1/notes.md`, 04:20); the loop run was queued.
- **Plain multi-turn recall**: C1 (six questions, facts from earlier turns) right in 2 of 2 real runs (review 6, "What
  the nine real runs say", item 1).
- **Tool calls**: weather called 7 of 7 runs and its result spoken 7 of 7 (three voices; five of the seven are one
  voice, whose call is the same at every seed); a timer 3 of 3; a slow tool interrupted by "never mind" is closed,
  its late result kept as a note and used when asked, 3 of 3 (`untracked/lane7/notes.md`).

**What does NOT work with the small model alone** (TEST halves and reviews; review numbers where they differ):

- **The end of turn is in effect a hold of 0.6 s.** At its first question the model says "finished" for 44 of 58
  finished sentences and for 31 of 39 pauses longer than the hold; with the hold, 36 of 39 such read pauses and 19 of
  22 meeting pauses are answered aloud (review 6, H4). A plain wait of 1.0 s, with no model, answers every finished
  read sentence within 1 s and is heard early in 4 of 72 long read pauses, against 36 of 72 for the model with the
  0.6 s hold; on a meeting's thinking pauses the model is heard early 19 times in 22 against 22 of 22 for a clock,
  an advantage seen on DEV that did not hold on new voices (`docs/decisions.md:79-128`). In the real loop both
  0.8 s pauses inside a sentence were answered (review 6, item 9).
- **Interruption detection behaves like a tripwire.** The first question works only through its English example words
  (`docs/decisions.md:170-196`); "okay, maybe" or "oh" stop it 29 of 42 times on TEST-2; the second question says
  "asked to stop" to almost anything after a short engine text (42 of 46 words that are not stop requests), and
  first syllables stop the engine 62 times in 64, 53 of them by the first question (review 6, H2).
- **What it says after an interruption is right about two times in three at best**: 35 of 56 by the script on TEST
  (`docs/decisions.md:348-359`); 20 of 30 by the reviewer's reading (review 6, H5). After "wait" or "hold on" it stops
  and then talks again, and a bare "stop" is left silent only by a bar on a probability, the model's own answer being
  to speak (review 6, H3); "what did you just say?" gives unsaid words as said; with no note it invents what it was
  about to say (review 6, H6); the after-stop question can go mute on a polite objection (review 6, H3).
- **The tests that fooled us**: generated speech only, then wordings chosen on the clips reported (review 3, H3);
  "pauses" that were 80 ms dips (review 3, H5); a TEST half sharing phrases with DEV (review 6, H1); "0 of 48" true
  by construction (H6); a judge's selection score reported as its accuracy (H8); a rig verdict that counts runs, not
  conversations (H11); word counts presented as readings (H5). The protocol that followed:
  `docs/evaluation-protocol.md` (criteria written first, a hash split, TEST run once, baselines, controls).
- **What has not been measured at all**: nothing under "holds" was measured on the owner's own voice, room or
  speakers. His one recorded session was used for tuning, and on it the frozen build stayed silent after his own
  polite objection (review 6, H3). The "two times in three" above averages over the easy kinds: in the nine real
  runs of the acceptance conversations the follow-ups he named fail more often than not ("go on" gave nonsense in
  2 of 2; "what did you just say?" gave unsaid words as said in 2 of 2; the engine spoke of itself in the third
  person in 3 of 9 runs, and the rig passed those: review 6, H7). His next recorded session is the first real test.

## Scope

### In scope

- Keeping this record current until the track is promoted or dropped: each later measurement that changes a line
  above is added here with its file.

### Out of scope

- Any fix to the engine; the engine's own `docs/decisions.md` stays its source of truth.

## Acceptance criteria

- [ ] Every number above names a result file or a review section that still exists, or is restated with its source
      before that file is deleted.
- [ ] When round 7 (1365) and the writer measurement (1363) finish, their frozen TEST numbers are added here beside
      the baselines, with the reviews' caveats.
- [ ] The owner has read this record before any item of the track is promoted (1369).

## Receipts

- `abstractengine` `450803d`: `docs/DESIGN.md`, `docs/decisions.md`, `docs/evaluation-protocol.md`.
- `abstractengine/untracked/REVIEW-1.md` to `REVIEW-6-decisions-acceptance.md` (summaries and "what the owner will
  notice"); `untracked/ARCHITECTURE-2.md`.
- `abstractengine/untracked/lane1/bench.md`, `lane2/notes.md`, `lane5/notes.md`, `lane6/notes.md`,
  `lane7/notes.md`, `lane12/notes.md`, `round4/` to `round6/notes.md`.
