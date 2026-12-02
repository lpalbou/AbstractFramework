# Live Engine Proposed Track

Status of everything in this folder: PROPOSED. Nothing here is scheduled and nothing here is built. The owner asked,
on 2026-12-02, for the idea to be recorded as proposed items: "do not implement it, but create proposed $backlog
items on this."

## The idea

AbstractEngine is a local Rust repository (`abstractengine/`, never published; audited at commit `450803d`) that
holds a live spoken conversation with one small model that hears and speaks (Liquid AI's LFM3-Omni-2B, through
llama.cpp). In two days (2026-12-01 and 12-02) it gained: hearing while it speaks, a stop in about half a second at
the median, a record of what the person really heard, a ledger of the conversation, a memory rebuilt from words in long
conversations, tools, a terminal app and an acceptance rig. Item [1358](1358_where_the_live_engine_stands_on_2026_12_02.md)
is the record of what holds and what does not.

What does not hold with the small model alone is judgement. Six rounds of measurement and six adversarial reviews
found that its end of turn is in effect a hold of 0.6 s of quiet, that its interruption question behaves like a
tripwire, and that what it says after being interrupted is sensible about two times in three at best. It is fast,
and the owner values that speed.

The owner's proposal, in short: keep the small model as the FRONT of the conversation (it hears, speaks, reacts and
routes), and when a question needs more intelligence than the front model has, let the front model say so ("give me a
few seconds to think about it") and hand the question to a stronger MIND, whose answer the front model then speaks.
The track adds a third role that he did not propose, from the measurement he was told of ("so i had that question
too"): a stronger text model as JUDGE of turn-taking from the words, where that is better. Each of these is a role
behind a small interface, the model for each role is a setting, and the contract under them must leave room for models
that also produce images, music or video.

Two measurements bearing on this were running when the track was written and are reported as in progress, never as
results: a stronger text model (Qwen3.5-4B) judging turn-taking on the words (`abstractengine/untracked/round7/`), and
a stronger text model writing the words that the small model speaks (`abstractengine/untracked/lane7/`).

## The owner's words (verbatim)

2026-12-02, after being told that the small speaking model alone gives clocks and tripwires for turn-taking and about
6 sensible replies in 10 after an interruption, and that a stronger text model was being measured for the judgements:

- "so i had that question too. provided it already works like that (even imperfect), that's fantastic due to the
  speed. and we should do everything we can to improve our engine and handling of the model while making sure the
  engine is built on the proper abstractions, so it can accomodate other models over time with that type of
  architecture and capabilities (quite possibly we may have models that also generate music or image or even
  video)."
- "THEN, maybe lfm3 can be uses for general undertanding and routing in those dialogue, and if it needs better
  intelligence, to explain that it needs to think about it eg \"give me a few seconds to think about it\", and then
  route the question to a higher-end model (locally, that would be the qwen flash next, but of course, this should be
  customizable). that way the general understanding, speaking, interruption would still be extremely fast, but if
  we geneuinely ask hard questions, another model would be requested to help and its answer routed back to lfm3 ?"
- "do not implement it, but create proposed $backlog items on this."

2026-12-01, the goal of the engine:

- "'live speech' for me would be more listening + speaking at the same time, and with a 'smart listening' that would
  use the llm intelligence to understand if it should interrupt to correct or participate, or if i have indeed
  finished and i am awaiting for a response? a smarter discussion system that would be realtime listening and
  generation."
- "it should know where it stops, but where it continues depend how i interrupted it - if i said stop, it should
  stop; if i say wait, what was it again? or give me more precisions about x etc... then we are entering another
  branch of the dialogue; it would become a genuine conversation."
- "make sure this fully works. […] make sure this can work with multi turn conversations and that we can truly
  interrupt the model and change in realtime their thinking and our interactions."
- On the small model: "it is surprisingly excellent, nearly on par with qwen 3.5 9b."

Standing rules that bind any design here (`abstractengine/docs/DESIGN.md:21-29`; the timer in
`abstractengine/docs/evaluation-protocol.md:20-21`; one package per model family in his clarification of 2026-11-30,
quoted in the universal-engine track): our code MIT; dependencies
MIT/Apache/BSD and low level (llama.cpp, mlx, mlx-lm, mlx-vlm accepted; never a vendor's package, never one package
per model family); Rust where possible; a judgement about language is made by a model, never by matching words and
never by a timer deciding alone; no layer that hides a cause; performance first; settings are flags or files, never
environment variables.

## The items

| Item | One line | Depends on |
|---|---|---|
| [1358](1358_where_the_live_engine_stands_on_2026_12_02.md) | The record: what was built, what holds, what does not with the small model alone, and the protocol that followed the tests that fooled us. | none |
| [1359](1359_roles_in_a_live_conversation_front_judge_and_mind.md) | The abstraction: FRONT, JUDGE and MIND as roles behind small interfaces, one model allowed to hold several, the model per role a setting. | 1358 |
| [1360](1360_the_front_model_decides_when_a_turn_needs_a_stronger_mind.md) | The routing decision: the front model judges whether a turn needs more than it has, measured against "never route" and "always route". | 1359, 1367 |
| [1361](1361_what_the_person_hears_while_the_mind_works.md) | What is said or played while the mind works: the holding line, the wait sound, timing, and that all of it stays interruptible. | 1359, 1369 |
| [1362](1362_the_mind_reached_through_abstractcore.md) | Any model as the mind, local or remote, through AbstractCore's providers; the seam between the Rust engine and the Python framework; streaming; cancel. | 1359 |
| [1363](1363_the_minds_answer_spoken_by_the_front_model.md) | The answer routed back: fidelity of speaking words it did not write, sentence-by-sentence start, what enters the front model's memory. | 1359, 1362 |
| [1364](1364_interrupting_a_routed_turn.md) | The person speaks while the mind thinks or while its answer is spoken: stop, cancel, redirect, what is kept; the state table extended. | 1361, 1362, 1363 |
| [1365](1365_turn_taking_judged_by_a_stronger_text_model.md) | The JUDGE role: finished or not, interruption or backchannel, what the person wants after a stop; under measurement (round 7). | 1359 |
| [1366](1366_an_engine_contract_for_models_that_do_more_than_speak.md) | Capabilities declared by the backend and typed pieces of output (text, speech, tool call; later image, music, video); the input side; other engines. | 1359; root 1353 |
| [1367](1367_proof_for_a_routed_conversation.md) | The acceptance conversations extended to routed turns, and the lessons of the six rounds written as rules. | 1358 |
| [1368](1368_the_live_engine_inside_the_framework.md) | Where a live conversation would be used (Assistant on desktop, phone, watch; gateway), what each needs, in which order: a map. | 1362, 1366 |
| [1369](1369_live_engine_operator_decision_gate.md) | OPERATOR DECISION GATE: the local mind, models kept loaded, the hold, what is said while thinking, licences, the conditions to start. | none (the others wait on it) |

Reading order: 1358, then 1369, then 1359. The others are reference for whoever picks the idea up.

## The roles, and one routed turn in time

```
                 microphone                                        speaker
                     |                                                ^
          +----------v------------------------------------------------+---------+
          |                 the conversation loop (abstractengine-core)          |
          |   hears while speaking, stops, records what was heard, keeps a ledger |
          +----+------------------------+------------------------+---------------+
               |                        |                        |
     +---------v---------+   +----------v----------+   +---------v-------------+
     | FRONT (one model  |   | JUDGE (a text model)|   | MIND (any model, local|
     | that hears and    |   | turn-taking from    |   | or remote, through    |
     | speaks: LFM3 now) |   | the words: finished?|   | AbstractCore): hard   |
     | reacts, speaks,   |   | interruption? after |   | questions, as words,  |
     | decides to route  |   | a stop, what wanted?|   | streamed, cancellable |
     +-------------------+   +---------------------+   +-----------------------+
     One model may hold several roles (today the front holds all three).
     Which model holds which role is a setting, never a name in the code.

time ->  0 s        0.6 s      ~1 s                  ~3 to 10 s (unknown)      ...
person   |== hard question ==|..quiet..........................................
loop       end of turn judged (front or judge)
front                         "give me a few seconds..." (its own voice, interruptible)
                              routes: question + conversation as words -> MIND
mind                          |--- thinks (streams text, cancellable) ---|
front                                                  speaks the answer, sentence
                                                       by sentence, as it arrives
person   may interrupt anywhere: the voice stops (about 0.5 s today), the mind is
         cancelled or told what was added; the ledger keeps what was heard
```

The times in the diagram are the shape of the idea, not measurements: the 0.6 s is the shipped hold
(`speaking.play_after_quiet_ms`), the stop time is the measured median (1358; 2.1 s at the 90th centile); the mind's
time is unknown until 1362 is measured.

## How this track relates to the universal-engine track

The [universal-engine track](../universal-engine/README.md) (1350 to 1357, 2026-12-01) is about ONE engine for the
mathematics of models that hear, see, reason and speak, the same on Apple, NVIDIA and AMD hardware. This track is
about how a conversation USES several models through the engine that exists today (llama.cpp linked from Rust), and
what the engine's contract must say so that other models and other engines can stand behind it later. They meet at
the contract: [1353](../universal-engine/1353_engine_contract_between_abstractcore_and_a_speaking_model_engine.md)
writes the promises AbstractCore needs from any engine; [1366](1366_an_engine_contract_for_models_that_do_more_than_speak.md)
writes the same from the conversation's side and must stay consistent with it. Neither track starts the other.

## Non-goals

- No implementation. Each item's acceptance criteria describe an outcome, not assigned work.
- No change to the engine's repository from this track: it is being worked on by other workers.
- No choice of model made here: the models named are those measured or named by the owner; the choice is his (1369).

## Sources

- Engine repository `abstractengine/` at `450803d` (2026-12-02); round 7's protocol and scripts were uncommitted in its
  working tree when read.
- `abstractengine/docs/DESIGN.md`, `docs/decisions.md`, `docs/evaluation-protocol.md`; the plan
  `abstractengine/untracked/ARCHITECTURE-2.md` and `ARCHITECTURE-2-files.md`; the reviews
  `abstractengine/untracked/REVIEW-1.md` to `REVIEW-6-decisions-acceptance.md`; the workers' notes under
  `abstractengine/untracked/lane*/` and `round*/`. All under `untracked/` are scratch and may be deleted: the facts
  used are restated in the items.
- AbstractCore at `b0ea074f` (read only; the local checkout, the tip of the branch `lfm3-addition`, six commits ahead
  of `origin/main` `f5cf410f`): `abstractcore/core/types.py`, `abstractcore/capabilities/`,
  `abstractcore/decision/`.
- The owner's recorded sessions were not opened for this track and nothing he said in them is quoted.
