# 1365 — Turn-taking judged by a stronger text model: the JUDGE role, under measurement

> Package: abstractengine (a local repository, not published)
> Type: task
> Created: 2026-12-02
> Priority: normal
> Labels: live-engine, turn-taking, judge, decisions, measurements, evaluation-protocol, not-started

## Summary

PROPOSED, with a measurement in progress. The JUDGE role (1359) makes the turn-taking judgements from the words:
has the person finished; is this an interruption or a backchannel ("mm-hm"); and after a stop, what does the person
want (only stop, wait, say it again, the rest, a different answer, a new subject). With the small model alone these
are, respectively, a 0.6 s clock, a tripwire, and a question that asks the wrong thing (1358). A study of a stronger
text model (Qwen3.5-4B) asked on the words, round 7, was running when this item was written: its protocol and sets
exist, no DEV or TEST result does. This item records the question, the baselines a real judgement must beat, what
six rounds on the small model taught, the cost in memory and time, and the split between a fast reflex on the sound
and a slower judgement on the words.

## Why

Owner, 2026-12-01: "[…] with a 'smart listening' that would use the llm intelligence to understand if it should
interrupt to correct or participate, or if i have indeed finished and i am awaiting for a response?" And: "[…] if i
said stop, it should stop; if i say wait, what was it again? or give me more precisions about x etc... then we are
entering another branch of the dialogue […]". On the small model: "it is surprisingly excellent, nearly on par with qwen
3.5 9b." On 2026-12-02, told that the turn-taking is clocks and tripwires and that a stronger text model was being
measured: "so i had that question too."

The owner's rule binds the method: a judgement about language is made by a model, never by a word list, a word count
or a timer deciding alone (`abstractengine/docs/DESIGN.md:26`; `docs/evaluation-protocol.md:19-21`). The baselines
below are bars to beat, never methods.

## Current code reality (audited 2026-12-02, abstractengine `450803d`; round 7 uncommitted in the working tree)

- **The seam exists.** A strategy with `judge = "text"` is put to a `Judge` instead of the front model
  (`crates/abstractengine-core/src/judge.rs:10-18`; `conversation/listen.rs:910-919`); `TextJudge` implements it over
  llama.cpp (`crates/abstractengine-llama/src/judge.rs:508-616`). The shipped prompt file uses no judge, and the
  terminal app passes none (`crates/abstractengine-talk/src/main.rs:403`).
- **What six rounds taught** (`docs/decisions.md`; reviews 3 and 6): the end of turn follows the length of the quiet,
  not the words (review 3, N3; review 6, H4); the interruption question discriminates only through its example words
  "mm-hm", "yeah", "okay" (`docs/decisions.md:170-196`), and a second question added for one-word stops says yes to
  "okay", to first syllables and to whatever follows a short engine text (review 6, H2); the after-stop question
  ("does the person want an answer now?") is the wrong question: a polite objection can be left unanswered and
  "wait" is answered (review 6, H3). Earlier text judges (AbstractCore's Kev-4B and Lev) followed the meaning, AUC
  0.82 to 0.84 both ways round in round 3 (`docs/decisions.md:482-483`), but did "not beat the conversation model as
  the loop uses it", which is why the plan had called a second model for the decisions "Not recommended"
  (`untracked/ARCHITECTURE-2.md:446-447`).
- **Round 7, in progress** (`docs/evaluation-protocol.md`, section "Round 7", written 11:30 before any run;
  `untracked/round7/notes.md`): the judge is given the last exchanges as text (the engine's words as heard), the
  person's words as transcribed by the front model, the quiet in seconds, one plain question, and answers from fixed
  choices read from its probabilities. Three judgements: finished or not (real pauses only); interruption or
  backchannel (lines written for the round, TEST holding no phrase any earlier round measured, new voices, real
  engine texts); after a stop, one of six answers, each with what the loop must put in memory (STOP, WAIT, REPEAT,
  REST, CHANGE, NEW). Sets built (decision 1: 1,376 DEV and 879 TEST questions; decision 2: 957 and 891; decision 4:
  402 and 318). A smoke run on 30 DEV items showed the harness works with both models loaded. The DEV queue was
  waiting for the GPU. No number from this round is a result.
- **The rig's judge** for content checks is the same Qwen3.5-4B: 97 of 102 on the table it was chosen on, 73 of 102
  with the questions turned round (review 6, H8: a selection score, not a test).

## The baselines a real judgement must beat (protocol "Round 7")

- The shipped questions to the small model, as the loop asks them.
- For "finished?": a plain wait of W seconds, W from 0.6 to 3.0 s; the judge must answer 9 finished sentences in 10
  within 1 s AND be heard early in fewer long pauses than a wait of 1.0 s, or the document says in one line that the
  judge does not know when the person has finished.
- For "interruption?": the rule "the first transcript of three words or more stops the engine".

## Cost, and the split between a reflex and a judgement

- Measured in the smoke run (`untracked/round7/notes.md`, 11:46): judge 99 to 164 ms a question with 3 turns of
  context; the small model's own question 34 to 45 ms; both models loaded: peak footprint 2.17 GB, maximum resident
  5.9 GB. The protocol's target: transcription and judge together under about 250 ms.
- A judgement from words needs words: review 1 put it plainly, "A stop decided by the model needs at least one word
  and one decision: about a second" (`untracked/REVIEW-1.md`, "The design bet", item 4). The fast reflex stays on
  the signal (the voice lowered at the first sound, about 100 ms; a reply held until the quiet reaches the hold); the
  slower judgement decides on the words. Neither a timer nor the level detector decides alone.

## Scope

### In scope

- The JUDGE role's three judgements, their measurement under round 7's protocol, and the cost.

### Out of scope

- Routing to a mind (1360). Choosing to keep the judge loaded (1369).

## Acceptance criteria

- [ ] Round 7's TEST is run once after its freeze, and its tables print the judge beside every baseline.
- [ ] Each judgement's controls pass (the question turned round ranks the items the same way; the engine's words
      changed alone change at most 1 outcome in 10), or the judgement is reported as not believed.
- [ ] For each judgement, the document says in one line, in a person's terms, whether the judge beats its
      baselines on TEST; 1358 is updated with that line.
- [ ] The time per question and the memory with the judge loaded are printed with the machine's load.
- [ ] The owner's own next recorded session, labelled, is run once with the frozen method and reported apart.

## Receipts

- `abstractengine/docs/evaluation-protocol.md` ("Round 7", uncommitted at `450803d`); `untracked/round7/notes.md`,
  `untracked/round7/sets/`, `untracked/round7/results/` (smoke only at the time of writing).
- `abstractengine/docs/decisions.md`; `untracked/REVIEW-3-decisions.md`, `REVIEW-6-decisions-acceptance.md` (H2 to H4, H8).
- `abstractengine/crates/abstractengine-core/src/judge.rs`; `crates/abstractengine-llama/src/judge.rs`.
