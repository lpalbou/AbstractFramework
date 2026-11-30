# 1353 — The engine contract: the small interface between AbstractCore and any engine that hears, sees, reasons and speaks

> Package: abstractcore (the contract and its tests), any engine behind it
> Type: task
> Created: 2026-12-01
> Priority: low
> Labels: universal-engine, idea, contract, speech, interruption, mlx-vlm, not-started

## Summary

PROPOSED, an idea kept for later, with one part that is useful now. Whatever runs the model (mlx-vlm today, a
universal engine one day, llama.cpp, a hosted service), AbstractCore needs the same small set of promises from
it: open these files; say what you can do with them on this machine; given a conversation, produce pieces (a
piece of text, a short piece of speech with its sound, later an image) until told to stop; remember the
conversation; say what was reused. This item writes those promises down in plain words. It does not depend on
the engine ever being written: it is also the list the mlx-vlm route chosen on 2026-12-01 has to meet, and the
only thing that would let two engines be compared fairly (1357).

## Why

Operator, 2026-12-01, on the route for now: "try to make it as clean architecturally as possible, while enabling
ALL functionalities of lfm3, including live speach/interruption etc." On the idea: "a universal engine and
abstraction that would work the same across mlx, nvidia and amd". Earlier question: "would it be better at
orchestration multimodal inputs and outputs?"

Ruling: "what i do not want is vendor specific package (eg one for lfm, one for qwen, one for flux, one for
xxx)". A contract with no model family in it is what keeps the code above the engine free of vendors.

## Current code reality (audited 2026-12-01, abstractcore `f5cf410f`)

What AbstractCore asks of an engine today, and where it is silent.

- **Pieces of an answer.** A stream is a series of `GenerateResponse` objects with text, tool calls and notes
  (`abstractcore/core/types.py:85-94`). There is no place for sound. Asking for any output other than text with
  streaming is refused (`abstractcore/providers/base.py:2916-2919`).
- **Stop.** The caller passes a `cancel_event`; the MLX provider checks it at each token and raises
  `GenerationCancelledError` (`abstractcore/providers/generation_cancel.py`; `providers/mlx_provider.py`,
  stream loop). What was produced before the stop is not returned as a result; one code path keeps it as a
  diagnostic only.
- **Memory of the conversation.** A `prompt_cache_key` lets a later call reuse what was already read
  (`providers/mlx_provider.py:1576`). For models whose internal state cannot be rewound piece by piece, the
  provider keeps a copy taken before generation. A stopped answer leaves the memory at that copy.
- **What a model can do.** One registry entry per model name answers "sees, hears, speaks", whatever engine runs
  it. Facts that depend on the engine exist in four separate corners: speculative decoding per engine
  (`providers/speculation.py:229-249`, `:434-453`), a check that the image part is really in the files (MLX
  only), a table of the architectures the installed llama.cpp knows, and the decision-model loader's refusals.
  For LFM3-Omni the registry's "hears, speaks" was true on no engine path on 2026-11-30.
- **What reached the model.** A record of delivered and dropped attachments exists for one provider and for
  images (`abstractcore/media/delivery.py:49`). Elsewhere an attachment can be lost without a word.
- **Several conversations at once.** The provider says yes or no (`providers/mlx_provider.py:363`).
- **What mlx-vlm offers for LFM3 today** (the same file in 0.7.12 and 0.8.1, read in `untracked/lfm3/env`): a loop that hands out one piece at
  a time, either a text token or the twelve codes of 80 ms of speech (`mlx_vlm/models/lfm3_audio/lfm3_audio.py:193`);
  a separate decoder from codes to sound; earlier speech of a conversation given back as codes. Its README says
  that reading sound while it arrives and decoding speech while it is made "are not implemented".
- **What llama.cpp offers**: a realtime connection with a cancel event and no way to say how much was heard
  (its server README, read 2026-11-30).

## The contract, in plain words

An engine that meets it promises the following. Clauses 7 to 9 are optional abilities, declared under clause 2.

1. **Open.** Given a folder of model files, open it, or say exactly why not (unknown architecture, a missing
   file, not enough memory). Never run code found in the folder.
2. **Say what you can do here.** For these files on this machine: which inputs (text, image, video, sound), which
   outputs (text, speech, later image), which optional abilities. Each answer is yes, or no with a reason. It is
   computed from the files and the machine, never from the model's name.
3. **Produce pieces, in order.** Given a conversation (messages with text and attached items) and the outputs
   wanted, hand out pieces as they are made: a text token; a piece of reasoning, marked as such; a tool call; a
   piece of speech of fixed length with its raw sound and its place in time; later an image. Text and speech
   pieces come in the order the model made them.
4. **Stop at the next piece.** A stop request takes effect before the next piece: one token, or one piece of
   speech (80 ms for LFM3). The engine then reports what it had produced, and stays usable.
5. **Remember, and return to a known point.** Keep the reading of a conversation under a key; reuse it when the
   next call starts with the same content; report how much was reused. After a stop, or when the caller says
   "only this much of your last answer was heard", return at least to the start of that answer without reading
   the whole conversation again.
6. **Say what arrived.** For each attached item: delivered, with its size in tokens, or not delivered, with a
   named reason. Nothing is dropped in silence.
7. **Read input as it arrives** (optional). Accept sound in chunks while the person is still speaking.
8. **Two-way mode** (optional). Listen while speaking, with no turns. A separate way in, never mixed with
   clause 3, because every project that tried found it does not fit a turn.
9. **Several at once** (optional). Say whether several conversations can run together and what they share.
10. **Numbers with every call.** Time to the first piece, tokens per second, speech pieces per second, memory
    in use, how much was reused.
11. **No vendor words.** Nothing in the interface names a model family, a special token, a sentence to put in
    the prompt, or a file format. Those stay inside the engine.

## Questions the contract cannot settle without measurements

- **What "heard" means for a speaking model.** LFM3 writes its text ahead of its voice (six tokens, then about
  one second of speech). A "heard" mark computed from the text position is wrong by half or more, by
  construction (review of 2026-11-30, finding 1). Two repairs were named and neither is designed: give the model
  back its own sound codes cut at the heard piece; or transcribe the heard sound. Clause 5 is written so either
  can be used.
- **How the "heard" mark reaches the engine**: as a separate command when the person interrupts, or with the
  next question. The review argued for the second: generation is usually finished when the person cuts in.
- **What may be spoken.** Speech that follows the text as it is written will speak things that must not be
  spoken (code, tables, tool calls). Whether that filter belongs to the engine or above it is open.
- **Choosing a voice and a language** without a vendor sentence in the prompt (LFM3 picks them from one).

## Routes

| Route | For | Against |
|---|---|---|
| 1. Write the contract and a set of tests in AbstractCore now; the mlx-vlm route is the first engine made to pass it | The route chosen for now gets a clear target. A later engine, ours or adopted, is judged by the same tests. | Work before any second engine exists. |
| 2. Leave it unwritten, as today | Nothing to do. | Each engine path keeps its own behaviour; the false "hears, speaks" claims of 2026-11-30 were the result. |
| 3. Take an outside interface as the contract (the realtime event names that llama.cpp, mlx-vlm and others share) | Known vocabulary. | It covers pieces and stop, not "what can you do here", memory, or what arrived. |

## Scope

### In scope

- The wording of the promises and the tests that check them.
- A table showing, for each engine path AbstractCore has, which clauses hold today.

### Out of scope

- How apps, the gateway and the runtime carry speech and interruptions (the LFM3 design).
- Any engine code.

## Acceptance criteria

- [ ] The contract is written in AbstractCore's documentation, in words a program author can read, with an ADR
      if a route other than 2 is chosen.
- [ ] Each clause has at least one test that fails when the promise is broken (for clause 6: remove the image
      delivery and the test goes red).
- [ ] The mlx-vlm route passes clauses 1 to 6 and 10 on LFM3-Omni with real weights, or each failing clause is
      listed with its reason.
- [ ] A table lists, per engine path (mlx-lm, mlx-vlm, Transformers, llama.cpp, LM Studio, hosted services),
      yes or no for every clause.

## Receipts

- abstractcore `f5cf410f`: files and lines cited above.
- `untracked/lfm3/REVIEW.md` (2026-11-30): findings 1, 6 and 7; `untracked/lfm3/findings/3-core-request-path.md`
  and `4-registry-and-capability-claims.md` for the audit behind "Current code reality". Restated here.
