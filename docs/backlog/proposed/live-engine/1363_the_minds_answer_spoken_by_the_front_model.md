# 1363 — The answer routed back: the front model speaks words it did not write

> Package: abstractengine (a local repository, not published)
> Type: task
> Created: 2026-12-02
> Priority: normal
> Labels: live-engine, routing, speech, fidelity, memory, measurements, not-started

## Summary

PROPOSED. Once the mind (1362) has answered, the front model speaks the answer in its own voice. This raises four
questions, each answerable by measurement: does the front model say the given words faithfully (the model's facts
file says its voice garbles numbers, names and URLs when reading a given text); can it start on the first sentence
while the mind is still writing the rest; what enters the front model's memory (the words as heard, as for its own
replies, so that "what did you just say?" and "go on" keep working); and should the front model read the answer
word for word or rephrase it in its own words. A measurement of a stronger text model writing words for the small
model to speak was under way when this item was written; what exists of it is reported as in progress.

## Why

Owner, 2026-12-02: "[…] if we geneuinely ask hard questions, another model would be requested to help and its answer
routed back to lfm3 ?" And, 2026-12-01, on interruptions: "it should know where it stops, but where it continues
depend how i interrupted it […]". A routed answer that the front model does not hold in its memory as what it said
would break exactly that: after a stop it would not know what it had said.

## Current code reality (audited 2026-12-02, abstractengine `450803d`)

- **No call speaks given words.** The `Backend` has `say(text)` (words into the memory as someone's turn) and
  `start_reply` (the model writes and speaks its own reply), nothing that speaks a given text
  (`crates/abstractengine-core/src/backend.rs:250, :314`). Round 5 said so: "the conversation model has no call that
  speaks given words" (`docs/decisions.md:379-381`).
- **The known limit**: "Its voice garbles numbers, names and URLs when reading a given text." (`docs/DESIGN.md:175`).
- **The engine's past words** can be written into its memory as its own turn (`begin_turn(Speaker::Engine)` + `say`,
  used by the rebuild; `untracked/lane2/notes.md`, 22:26), and a stopped turn is kept as the words heard
  (`commit_heard`, `write_interrupted_turn`; `backend.rs:325, :351`).
- **Measured so far (in progress, `untracked/lane7/notes.md`, "Round 3"; files under `untracked/lane7/w/`; DEV
  material, one run, not frozen):**
  - Asked in speech-only mode to "say exactly these words", the model babbled (pooled word error 1.42; two runs to
    the 120 s limit; `w/speak-speechmode.jsonl`): speech mode alone has no text to follow.
  - Asked in text-and-speech mode, the way the loop speaks (it writes the words, then says them; 30 texts: 15 answers
    full of numbers and dates by Qwen3.5-4B, 15 replies by LFM3-1.7B; `w/speak.jsonl`): what it WROTE matched the
    given text word for word 23 of 30 times (word error 5.3 %: a closing sentence dropped twice, "two hundred and
    forty" written "240"); what it SAID against what it wrote, its sound transcribed back by the front model itself:
    word error 3.3 %, 23 of 30 exact; numbers given as words came back right. First audible frame p50 169 ms after the
    start.
  - On the replies after an interruption (60 DEV situations as text), a Qwen3.5-4B writer made sense 38 of 52 by the
    round-5 script, the same as the front model alone (38 of 52); by one worker's reading of 30 of them, 26 of 30,
    against 24 of 30 for the front model as read by another worker on the same 30. The script is mostly word counts
    (review 6, H5): a direction, not a result.

## Proposed

- **Words written for speech.** The mind is asked for spoken sentences (numbers, dates and names as words, no lists or
  markup); the measurement above suggests the garbling came from digits and symbols in the text.
- **Sentence by sentence.** The front model starts on the mind's first complete sentence and is given each next one
  as it ends; the stop between pieces is unchanged.
- **What enters the front model's memory**: the answer's words AS HEARD, written as its own turn, exactly as for its
  own replies; what was not heard is kept in the ledger as unsaid (`docs/decisions.md`, round 6).
- **Two ways to measure against each other**: read word for word (the front model given the text to say) and
  rephrase (the front model given the mind's answer as a note and asked to answer in its own words). Read keeps the
  content; rephrase keeps the voice and style but may change facts.

## Scope

### In scope

- A backend call that speaks given words, or the decision that rephrasing is enough; fidelity, timing and memory.

### Out of scope

- Choosing the mind (1362, 1369). Interrupting a routed answer (1364).

## Acceptance criteria

- [ ] On held-out texts written by the chosen mind (numbers, dates, names, units), the words said match the given
      words within a word error the owner accepts, measured by a transcriber other than the front model.
- [ ] The first sound of a routed answer comes within a bound the owner sets after the mind's first sentence ends.
- [ ] After a routed answer is interrupted, "what did you just say?" gives only the heard part and "go on" continues
      with the unsaid part, at least as often as for the front model's own replies, on the same TEST situations.
- [ ] "Read" and "rephrase" are compared in one table with the same material, and the choice is recorded.

## Receipts

- `abstractengine/docs/DESIGN.md:175`; `docs/decisions.md:379-387`.
- `abstractengine/untracked/lane7/notes.md` ("Round 3", in progress); `untracked/lane7/w/speak.jsonl`,
  `w/speak-speechmode.jsonl`, `w/sit/`, `w/read30-q4b.txt`.
- `abstractengine/untracked/REVIEW-6-decisions-acceptance.md`, H5 (what the round-5 script measures).
