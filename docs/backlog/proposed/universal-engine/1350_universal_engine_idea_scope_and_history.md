# 1350 — A universal engine for models that hear, see, reason and speak: the idea, its scope and its history

> Package: abstractframework (idea; would touch abstractcore, abstractvoice, abstractvision, abstractmusic, mlx-gen)
> Type: task
> Created: 2026-12-01
> Priority: low
> Labels: universal-engine, idea, engine, multimodal, speech, not-started

## Summary

PROPOSED, an idea kept for later, not planned work. The idea: one engine (the program that loads a model's
weights and runs its mathematics) for models whose single set of weights hears, sees, reasons and speaks, with
one abstraction that behaves the same on Apple (MLX), NVIDIA and AMD. The operator named its three faces
`mlx-lang`, `nvidia-lang` and `amd-lang`, and wants it in Rust. This item records what the idea is, what it would
and would not solve, how far it could reach, what each reach means for the other packages, and how a first,
smaller proposal was set aside. The seven other items of the track each take one question further.

## Why

Operator, 2026-12-01: "create a proposed $backlog plan / items for that mlx-lang, that i would like in rust, and
which would have nvidia-lang and amd-lang to get full portabilities. add all the options discussed + those we
might have forgotten. the goal would have been to have a universal engine and abstraction that would work the
same across mlx, nvidia and amd while being designed for those modern (crazy) models that are probably gonna do
more and more... so keep track of the idea and use all information at your disposal".

The same day, on what to do now: "but for the moment, let's go the simpler route with mlx-vlm and try to make it
as clean architecturally as possible, while enabling ALL functionalities of lfm3, including live
speach/interruption etc."

Rulings that frame it:

- "mlx-vlm is acceptable, so is llama.cpp. what i do not want is vendor specific package (eg one for lfm, one for
  qwen, one for flux, one for xxx). i still consider mlx-lm, mlx-vlm and llama.cpp as 'low level'"
- On "AbstractCore is the abstraction; the mathematics of one maker's architecture does not belong in it":
  "that i agree".
- "we divided the plugin (modality) per package.. without predicting that a single model would start doing
  everything (i find that crazy)"

## Current code reality (audited 2026-12-01)

What exists today, so the idea is judged against facts.

- **AbstractCore runs language models on Apple through mlx-lm and mlx-vlm.** Its MLX provider already has: a
  scheduler for several generations at once (`abstractcore/providers/mlx_provider.py:363`, built on mlx-vlm's
  batch generator, `providers/mlx_runtime.py:764`); speculative decoding with the model's own extra prediction
  heads, called MTP (`mlx_provider.py:3460`, `providers/speculation.py`); reuse of the conversation already
  read, called prompt caching (`mlx_provider.py:1576`, `providers/mlx_native_cache.py:115-150`); and the
  `qwen4_exp` architecture loaded with tables read from disk on demand (`providers/mlx_qwen4.py:1-7`, `:277`).
  That file states the division of work in its own words: "Upstream mlx-vlm owns the model graph and speculative
  cache rollback; AbstractCore owns artifact validation, lifecycle and the provider contract."
- **AbstractCore already has a small way to add one missing architecture.** `providers/mlx_hy_v3.py` (440 lines)
  adds the Hunyuan V3 model to mlx-lm "only when the installed mlx-lm has no module of that name, so a future
  upstream module always wins" (lines 1-17). Everything else the provider does keeps working.
- **AbstractVoice already contains a speech model written by us on MLX**: the Qwen3-TTS port, 2,394 lines in
  `abstractvoice/qwen3_tts/mlx/`, on `mlx` and `tokenizers`, inside the voice package, not in a new one.
- **mlx-gen is not an engine we wrote.** It is a fork of mflux ("Most credit for the current codebase goes to
  Filip Strand", `mlx-gen/ACKNOWLEDGEMENTS.md:3-5`), about 94,600 lines, depending on `torch`, `transformers`,
  `opencv-python` and `av` (`mlx-gen/pyproject.toml:26-47`). AbstractVision pins it in a one-minor window
  (`abstractvision/pyproject.toml:97`).
- **The engines in use carry many architectures**: mlx-lm 0.32.2 has 137 model files, mlx-vlm 0.7.12 has 258 model
  folders, llama.cpp knew 153 architectures at the version recorded in
  `abstractcore/assets/llamacpp_known_architectures.json` (counted 2026-12-01 in the scratch environment
  `untracked/lfm3/env`).
- **LFM3 exists in three engines today.** mlx-vlm since 0.7.11 (text, images, hearing, speech; 2,390 lines for the
  four models). llama.cpp since its 0.8.0 build (all four, speech through its own tools and server). And a Rust
  engine, mistral.rs, whose README says: "LFM3 family: text with LFM3, image and video with LFM3-VL, speech input
  and output with LFM3-Audio, and combined text, image, video, and audio with LFM3-Omni"
  (https://github.com/EricLBuehler/mistral.rs, README read 2026-12-01; not tested by us; see 1351).

## History of the first proposal

- **What was proposed (2026-11-30).** Inside the LFM3 design: a new Python package on MLX, working name
  `mlx-lang`, under AbstractCore, holding LFM3 written by us in seven parts: the language model; the image
  reader; the part that turns sound into input; the part that chooses the sound codes for each 80 ms of speech;
  the decoder from codes to sound; the loop that writes and speaks in one pass; and the loading of weights,
  tokenizer and chat template. Its size was taken from the existing MLX port: 2,390 lines. It was presented as
  "the twin of mlx-gen". It had no concurrency, no speculative decoding, no quantized cache and no expert
  streaming, and covered LFM3 only.
- **What the review said (2026-11-30).** (1) The framework already has the smaller way (`mlx_hy_v3.py`); for
  LFM3 text the same pattern would be about 300 lines. (2) The size left out what the port leans on and we would
  also own: the caches (3,834 lines), the generation loop (4,078), loading (2,423), sampling (539), the LFM2
  layers (568), image and video sizing (191 and 1,028): about 12,600 more lines, not all needed. (3) The rule
  "low-level libraries only" was applied two ways: mlx-vlm refused on Apple, llama.cpp accepted on NVIDIA.
  (4) The comparison with mlx-gen was inaccurate (see above). (5) An engine that owns its own language model per
  family does not carry to the next model: the reasoning half of Qwen3-Omni already runs in the existing engines.
  (6) One claim was wrong: mlx-vlm's LFM3 loop does hand out each token and each 80 ms of speech as it is made
  (`mlx_vlm/models/lfm3_audio/lfm3_audio.py:193`), so a caller can stop between two of them.
- **What its only real value was.** The code that makes a model listen and speak as a stream that can be
  stopped, with its memory of the conversation kept right. That value is real, and narrower than first claimed.
- **Why it was set aside.** The operator's rulings above make mlx-lm, mlx-vlm and llama.cpp acceptable bases,
  which removes the reason to rewrite the language model. The decision of 2026-12-01 followed.

## What the idea would solve, and what it would not

Would solve, if it existed and worked:

- One behaviour on three vendors, under our control, instead of three engines with three sets of abilities.
- One home for the new kind of model. Today the split is by what a program asks for (language in AbstractCore,
  speech in AbstractVoice, images in AbstractVision, music in AbstractMusic); a model that does several of these
  with one set of weights has no natural place.
- Our own rules for stopping, streaming and remembering, instead of each upstream's.
- A compiled engine other programs can call (Python, Swift, a server), with fewer Python dependencies to install.

Would not solve:

- The quality of any model.
- The cost of following new architectures. It raises it (1355).
- Two models competing for the graphics memory (root backlog 0991 and 1158).
- Anything about hosted providers or LM Studio, which stay outside any engine of ours.
- The licence of the weights a person downloads.

## Honest value against what exists

| | Has today | What an engine of our own would add |
|---|---|---|
| mlx-lm (MIT, Apple's MLX team) | Text models on MLX, batching, a quantized conversation cache, prompt caching | Nothing for text. Other vendors only if MLX is not used there (1352) |
| mlx-vlm (MIT, Neywa Labs) | Images, video, sound in, speech out for some models, three kinds of speculative decoding, loading experts from disk | Sound read while it is spoken and speech decoded while it is made (its README says these are not implemented for LFM3); AMD |
| llama.cpp (MIT) | All three vendors, 153 architectures, the LFM3 family with speech, a realtime connection with cancel | A way to use its speech from Python (today only declared, not wired); our own formats |
| mistral.rs (MIT, Rust) | By its README: text, images, video, sound, speech, image generation in one engine on NVIDIA and Apple | AMD; anything it lacks once tested. If its claims hold, most of this idea already exists (1351) |

## Routes (how far the engine would reach)

| Route | What it is | AbstractCore | AbstractVoice, AbstractMusic | AbstractVision, mlx-gen |
|---|---|---|---|---|
| A. Speaking models only | The engine holds only what the others lack: the loop that listens and speaks, its stop and its memory. The language model itself still comes from mlx-lm or mlx-vlm. | One more engine beside the existing ones, for a handful of models | Untouched. Dedicated speech and music models stay where they are | Untouched |
| B. Every language model | The engine replaces mlx-lm and mlx-vlm on Apple and stands beside or replaces llama.cpp elsewhere | The MLX provider is rebuilt on it. Hundreds of architectures to carry (1355) | Untouched at first; speech models that are language models could move later | Untouched |
| C. Every generative model | One engine also for image, video, music and speech generation: a shared core with mlx-gen's diffusion and transformer code | As B | Their engines move into it; the packages become thin capability layers | mlx-gen (a 94,600-line fork with its own dependencies) is merged or rewritten |
| D. Adopt, do not write | Use an existing universal engine (mistral.rs, or llama.cpp everywhere) and contribute what is missing | A new provider, or more use of an existing one | Untouched | Untouched |
| E. Contract only | No engine. Keep the small interface of 1353 and make every existing engine meet it | The contract and its tests | Untouched | Untouched |

Costs rise from E to C. Route E is what the decision of 2026-12-01 amounts to today. Route B is what the operator
called "violent"; it is, and nothing measured so far asks for it.

## The operator's questions, with short answers

| Question (operator's words) | Short answer | Where |
|---|---|---|
| "is that even a thing that is possible ?" | Yes in principle: llama.cpp runs on all three vendors, mistral.rs is a Rust engine on two, MLC-LLM compiles one model for many. Whether we can afford our own is the open question. | 1351, 1352, 1357 |
| "how much would you rewrite to get there?" | For LFM3 alone: 2,390 lines of model code plus up to about 12,600 lines of shared machinery. For every model: hundreds of architectures. | 1355 |
| "would it work only with lfm3 or with other models too ?" | As first proposed: LFM3 only. | Routes |
| "would it completely replace mlx-lm and mlx-vlm? it seems violent." | Only in routes B and C. | Routes |
| "why not in rust then, to be more performant and secured than python?" | Possible. Where the time really goes is not measured; Rust would protect our own code, not the vendor mathematics underneath. | 1351 |
| "would that present a real value compared to mlx-lm and mlx-vlm? … or was it just a dangerous stretch in proposal?" | As first proposed it was a stretch: one narrow value (see history). The larger idea has other possible values, all unproven. | this item |
| "only lfm3 or at the end everything? would you have merge with diffusions & transformers from mlx-gen ?" | That is the choice between routes A, B and C. | Routes |
| "would it be better at concurrency for both prefill and decode? … mtp and/or dflash and quantized kv cache? prompt caching?" | Not as first proposed: it had none. The existing engines have all of them; owning them is a cost unless a measured limit is hit. | 1354 |
| "would it be better at orchestration multimodal inputs and outputs?" | This is the one place a purpose-built engine could be better: one loop for words, speech and later images, with stop and memory. Unproven. | 1353 |
| "would it truly be optimized for mlx? would you at least use mlx or not even?" | First proposal: yes, on MLX. Universal: three ways to choose from. | 1352 |
| "what problem were you trying to solve?" | Two problems were mixed: where the code of a speaking model lives, and a reading of "low-level only" that the operator has since corrected. Neither needed a new engine. | history |
| "you do a parallel with abstractivison and mlx-gen, but it seems different, no?" | It is different. AbstractVision is the capability, mlx-gen its Apple implementation, adopted from mflux. For language that pair already exists: AbstractCore with mlx-lm and mlx-vlm. | reality |
| "would we have then build a nvidia-lang and amd-lang … using the asame abstractions?" | That is the idea recorded here. | 1352, 1353 |
| "would we be able to also stream experts to enable large model to run on small amount of vram?" | It exists today: mlx-vlm loads experts from disk on demand, and AbstractCore reads Qwen4's tables from disk. | 1354 |
| "what this means for all the abstractvoice, abstractmusic, abstractvision packages, as well as mlx-gen ?" | Nothing in routes A, D and E. Everything in route C. | Routes |

## Scope

### In scope

- Keeping the idea, its routes, the evidence and the operator's questions in one place.
- Pointing to the item that takes each question further.

### Out of scope

- Any implementation.
- The LFM3 work on the mlx-vlm route (designed separately).
- Changing how capabilities are split between packages today.

## Acceptance criteria

- [ ] The gate in 1357 has been evaluated with measurements, and the operator has chosen one route (A to E) or
      dropped the idea.
- [ ] Every question in the table above has an answer backed by a measurement or a dated source, or is closed
      as no longer relevant.
- [ ] If a route other than E is chosen: an ADR records where a model that reasons and speaks lives, before any
      code.

## Receipts

- Decision of 2026-12-01 (operator, quoted above).
- First proposal and its review, in scratch: `untracked/lfm3/DESIGN.md` (part 2, section 3; decision 1),
  `untracked/lfm3/REVIEW.md` (findings 3, 4 and 5; "Each new concept"). The facts used are restated here.
- Code audited: abstractcore `f5cf410f`, abstractvoice `0ad8689`, abstractvision `2144578`, mlx-gen `689119ae`.
- Web, read 2026-12-01: https://github.com/EricLBuehler/mistral.rs (README, `Cargo.toml`),
  https://pypi.org/project/mlx-lm/ and https://pypi.org/project/mlx-vlm/ (maintainers and versions).
