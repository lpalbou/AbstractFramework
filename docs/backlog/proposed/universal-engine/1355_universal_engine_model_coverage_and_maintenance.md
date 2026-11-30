# 1355 — Universal engine: what each new model architecture would cost us, and who carries that cost today

> Package: abstractframework (idea; a future engine), abstractcore (registry, providers)
> Type: task
> Created: 2026-12-01
> Priority: low
> Labels: universal-engine, idea, maintenance, model-coverage, parity-testing, licences, not-started

## Summary

PROPOSED, an idea kept for later. An engine is only useful for the models it can run, and new model
architectures appear every week. This item records how many the existing engines carry and how fast they add
them, what one architecture costs with the LFM3 family as the measured example, and the other things an engine
must own besides the model itself: tests against a reference, file formats, tokenizers and chat templates,
constrained output, sampling, embeddings, the preparation of images, video and sound, and the licences of what
is ported. It is the cost side of every route in 1350.

## Why

Operator's questions: "how much would you rewrite to get there? would it work only with lfm3 or with other
models too ? would it completely replace mlx-lm and mlx-vlm? it seems violent." and "i don't understand the
scope, only lfm3 or at the end everything?"

Ruling: "what i do not want is vendor specific package (eg one for lfm, one for qwen, one for flux, one for
xxx)". An engine with one folder per model family is close to that unless its coverage is broad.

## Current code reality (counted 2026-12-01)

**How many architectures the engines carry, and how fast they grow**

| Engine | Architectures | Growth observed | Maintained by |
|---|---|---|---|
| mlx-lm 0.32.2 (2026-10-16) | 137 model files | 119 in 0.31.3 (2026-04-22): 18 in six months | the MLX team's repository (`ml-explore/mlx-lm`) |
| mlx-vlm 0.7.12 (2026-11-04; 0.8.1 followed on 2026-11-23) | 258 model folders | 223 in 0.7.2 (2026-09-21): 35 in six weeks; four releases between 2026-10-28 and 2026-11-23 | Neywa Labs (`Neywa-Labs/mlx-vlm`) |
| llama.cpp | 153 architecture names at the version recorded in `abstractcore/assets/llamacpp_known_architectures.json` | not counted over time | the ggml organisation |
| Transformers 5.24.1 | 558 model folders | not counted over time | Hugging Face |
| AbstractCore's registry | 364 model entries describe models, not implementations | | us |

Counted in `.venv` and `untracked/lfm3/env` (`find <package>/models -maxdepth 1`), dates from PyPI.

**How fast a new family arrives upstream.** LFM3 was announced on 2026-10-27. mlx-vlm 0.7.11 with the four
models was released on 2026-10-28, and llama.cpp's build with them the same day. Transformers added the text
and image models natively on 2026-11-13. mlx-lm had not merged its LFM3 change on 2026-11-30. (Dates from the
projects' releases, read 2026-11-30.)

**What one family costs: LFM3, measured in the MLX port (mlx-vlm; the same files in 0.7.12 and 0.8.1)**

| Part | Lines |
|---|---|
| Text model | 343 |
| Image and video reader | 665 |
| Sound in, speech out (encoder, the part choosing sound codes, codec decoder, the loop) | 1,160 |
| The model that combines all of them | 222 |
| **The family** | **2,390** |
| Shared code those files lean on: conversation caches 3,834; generation loop 4,078; loading 2,423; sampling 539; LFM2 layers reused by the sound encoder 568; image and video sizing borrowed from two other models 191 and 1,028 | about 12,660 (not all needed) |

Two precedents of our own, for scale: one text architecture added beside mlx-lm is 440 lines
(`abstractcore/providers/mlx_hy_v3.py`); one speech model written on MLX is 2,394 lines
(`abstractvoice/qwen3_tts/mlx/`).

## What an engine owns besides the model

| Subject | What it involves | Evidence of the cost |
|---|---|---|
| Tests against a reference | Proving our implementation gives the reference's answers | The MLX port checks: the same token ids for six prompts; the last scores equal to within a few parts in a million at full precision; identical words on greedy decoding; identical speech codes only "with the reference's MaskGIT orders" (a fixed random order). At 8 bits the speech codes agree 91% of the time, so "equal to the reference" has to be defined per precision. |
| Weight formats | safetensors (plain numbers, cannot carry code), GGUF (llama.cpp's single file, plus a second file for image and sound parts), MLX's quantized files | Each engine reads its own; a model published in one must be converted for another (1354, feature 6). |
| Tokenizers and chat templates | Turning text into tokens, and a conversation into the exact text the model was trained on | Our hand-built prompt for LFM3 lacked the opening token and used the wrong "thinking off" marker (`untracked/lfm3/ground-truth/out/template-vs-abstractcore.json`, 2026-11-30); with the wrong marker the reasoning leaked into the answer on one engine. |
| Constrained output | Forcing valid JSON or a grammar while decoding | AbstractCore uses Outlines on MLX (`abstractcore/pyproject.toml:157`); llama.cpp has `--grammar` and `--json-schema`; mlx-vlm depends on `llguidance`. |
| Sampling | Temperature, top-k, top-p, repetition penalties; for speech a second set (LFM3 has `audio_temperature`, `audio_top_k`) | 539 lines in mlx-vlm. |
| Embeddings and reranking | Models that return numbers, not text | Present in llama.cpp (`--embedding`, `--rerank`) and as separate folders in mlx-vlm. |
| Preparing images, video and sound | Resizing rules per model, frame sampling, a video decoder, reading sound files, the sound transform | LFM3-VL: 64 to 16,384 tokens per image depending on size; a 20-megapixel image cost 16,170 tokens in a real run. The web apps record webm/opus, which needs a real decoder (AbstractVoice uses PyAV). |
| Sound codecs | The part that turns codes into sound differs per family (LFM3's, the one used by Moshi, Qwen's) | 197 lines for LFM3's decoder alone. |
| Licences of what is ported | Code we follow must be MIT, Apache or BSD | mlx-vlm's LFM3 files state "Adapted for MLX from the ... checkpoint reference implementation". The files in Liquid's repositories carry Apache-2.0 headers naming "The HuggingFace Team", inside repositories whose licence file is the LFM Open License. Clean references: Transformers for text and images, llama.cpp for everything. |
| Licences of weights | Separate from code, and the user's matter | LFM3 weights: commercial use only for organisations under US$10M of annual revenue. |

## Routes

| Route | Coverage | Cost per new family | For | Against |
|---|---|---|---|---|
| 1. Upstream carries the models; we add a small file when one is missing (today) | Everything upstream has: hundreds | Zero most of the time; a few hundred lines when we are ahead of upstream | Lowest cost; "a future upstream module always wins" | We wait for upstream when a family needs more than a file |
| 2. Our engine carries only the families we choose (speaking models) | A handful | A port each time: for LFM3, 2,390 lines plus what is shared | We own their behaviour | Close to "one package per vendor" in effect; every new speaking model is our work |
| 3. Our engine carries everything | Must match hundreds | The pace above: 35 architectures in two months for mlx-vlm alone | One engine | Not affordable without a team or automatic conversion from another engine's definitions |
| 4. Adopt an engine and contribute the families we need | That engine's list | A contribution per family | Shared maintenance | Their rules and pace |

## Scope

### In scope

- The numbers above and the list of what an engine must own.
- A method to estimate the cost of a family before starting it.

### Out of scope

- Porting any model.
- The registry corrections for LFM3 (part of the LFM3 work).

## Acceptance criteria

- [ ] The operator's list of families that matter in the next twelve months is written down (for example LFM3,
      Qwen-Omni, a full-duplex model), with the engine that runs each today.
- [ ] For one of them, the full cost of a port is estimated from the complete list above, not from the model
      files alone, and compared with the time upstream took to ship it.
- [ ] The licence source for each part of that family is named before any port is considered.

## Receipts

- Counts: `untracked/lfm3/env/lib/python3.12/site-packages/{mlx_lm,mlx_vlm,transformers}/models`,
  `.venv/lib/python3.12/site-packages/{mlx_lm,mlx_vlm}/models`, `abstractcore/abstractcore/assets/
  llamacpp_known_architectures.json` and `model_capabilities.json`, on 2026-12-01.
- The shared-code line counts are the review's (`untracked/lfm3/REVIEW.md`, finding 5, 2026-11-30).
- The port's validation list: mlx-vlm, `mlx_vlm/models/lfm3_audio/README.md` at tag v0.7.11, read 2026-11-30.
- Release dates: https://pypi.org/project/mlx-vlm/ and https://pypi.org/project/mlx-lm/, read 2026-12-01.
