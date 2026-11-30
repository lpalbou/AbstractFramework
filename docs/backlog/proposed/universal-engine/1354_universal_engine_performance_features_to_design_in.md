# 1354 — Universal engine: the performance features to design in, who has each today, and what owning it would cost

> Package: abstractframework (idea; a future engine), abstractcore (what its MLX provider uses today)
> Type: task
> Created: 2026-12-01
> Priority: low
> Labels: universal-engine, idea, performance, concurrency, speculative-decoding, cache, quantization, not-started

## Summary

PROPOSED, an idea kept for later. The first proposal of an engine of our own (2026-11-30) had none of the
features that make a model fast or small in memory. The operator asked about each of them. This item lists six
features, says in two plain sentences what each is, who has it today (with the file or the page), and what it
would cost to own it. The conclusion it supports: every one of them exists today in the engines AbstractCore
already uses, so an engine of our own starts behind on all six and must be designed around them from the first
day, because they interact.

Two words used below. "Prefill" is the model reading the conversation before it writes. "Decode" is the model
writing, one token (a piece of a word) at a time.

## Why

Operator's questions about the proposal: "would it be better at concurrency for both prefill and decode? would it
natively handle mtp and/or dflash and quantized kv cache? prompt caching?" and "would we be able to also stream
experts to enable large model to run on small amount of vram?"

Standing ruling: performance first, "the framework is already slow".

## Current code reality (audited 2026-12-01)

Versions read: abstractcore `f5cf410f`; mlx-lm 0.32.2 and mlx-vlm 0.7.12 as installed in `untracked/lfm3/env`
on 2026-12-01 (that scratch environment held mlx-vlm 0.8.1 the day before; the lines cited did not move);
llama.cpp's server README and mistral.rs's README as published on 2026-12-01.

### 1. Several conversations at once, for prefill and for decode

What it is: instead of serving one conversation and making the others wait, the engine advances several
together in each step. It needs a scheduler, and a separate memory for each conversation.

| Who | What exists | Where |
|---|---|---|
| mlx-lm | A batch generator and a batch call | `mlx_lm/generate.py:1541`, `:1939` |
| mlx-vlm | A batch generator | `mlx_vlm/generate/ar.py:2728` |
| AbstractCore | Its own scheduler on mlx-vlm's batch generator; the provider declares it. One sampling setup for the whole batch | `abstractcore/providers/mlx_runtime.py:764`, `:528`; `providers/mlx_provider.py:363` |
| llama.cpp | Server "slots", and "continuous batching ... (default: enabled)" | its server README, options `--parallel`, `--cont-batching` |
| mistral.rs | "Continuous batching support by default on all devices" | its README |
| Speaking models | mlx-vlm's LFM3 loop serves one conversation: "Batch size 1" | `mlx_vlm/models/lfm3_audio/lfm3_audio.py`, loop description |

Cost of owning: the scheduler, fairness between conversations, stopping one conversation inside a batch,
batched prefill, and tests under load. The last row is the only gap found: nobody was seen batching speech.

### 2. Speculative decoding (MTP, dflash)

What it is: a cheap guess of the next few tokens is made, then the main model checks the guesses in one step
and keeps the right ones; the text is the same, the steps are fewer. The guess comes from small extra parts of
the model itself (MTP, "multi-token prediction") or from a separate small model called a drafter (dflash is one
family of drafters).

| Who | What exists | Where |
|---|---|---|
| mlx-vlm | Three families: "Drafter family -- 'dflash', 'eagle3', or 'mtp'" | `mlx_vlm/speculative/` (`dflash.py`, `eagle3.py`, `mtp.py`), `mlx_vlm/server/cli.py:272-273` |
| AbstractCore | MTP on MLX, chosen per model and engine from the registry | `abstractcore/providers/speculation.py`, `providers/mlx_provider.py:3460`, `:3570`, `providers/mlx_qwen4.py:1-7` |
| llama.cpp | A draft model | its server README, option `--spec-draft-model` |

Cost of owning: undoing the model's memory when a guess is rejected (AbstractCore's own file leaves this to
upstream: "Upstream mlx-vlm owns the model graph and speculative cache rollback"), the extra parts per
architecture, and a proof that the output is unchanged.

### 3. Quantized key-value cache

What it is: while it works, a model keeps a memory of everything it has read, the "key-value cache", which grows
with the conversation. Storing it with fewer bits saves memory at a small cost in accuracy.

| Who | What exists | Where |
|---|---|---|
| mlx-lm | An option `kv_bits` | `mlx_lm/generate.py:305-310`, `:324`, `:348` |
| llama.cpp | A choice of storage types for it, down to 4 bits | its server README, option `--cache-type-k` |
| AbstractCore | Not offered: no `kv_bits` anywhere under `abstractcore/providers/` | search of 2026-12-01 |

A size, to judge the stakes: LFM3-1.7B kept 12,288 bytes per token in a real run on 2026-11-30, so 100,000
tokens are 1.2 GB. Cost of owning: one cache class per architecture (mlx-vlm's cache file alone is 3,834
lines), and its interplay with features 2 and 4.

### 4. Prompt caching

What it is: the engine keeps its reading of the start of a conversation, so each new turn reads only what is
new. It only works when the start is repeated byte for byte.

| Who | What exists | Where |
|---|---|---|
| AbstractCore on mlx-lm | A store per conversation key; only the new part is read | `abstractcore/providers/mlx_provider.py:1576` |
| AbstractCore on mlx-vlm | mlx-vlm's cache manager, with blocks kept on disk | `abstractcore/providers/mlx_native_cache.py:115-150` |
| llama.cpp | Reuse of the cache and saving it to disk | its server README, options `--cache-reuse`, `--slot-save-path` |
| mistral.rs | "prefix caching (including multimodal)" | its README |

Cost of owning: models whose state cannot be rewound piece by piece (LFM3 is one) need a copy taken before each
answer; a disk format; knowing when a stored reading is no longer valid; and the "cut at what was heard" case of
1353.

### 5. Streaming experts, and reading weights from disk on demand

What it is: a "mixture of experts" model contains many specialised blocks and uses only a few for each token.
Leaving the unused ones on disk and loading them when needed lets a model larger than the memory run, more
slowly.

| Who | What exists | Where |
|---|---|---|
| mlx-vlm | "page routed-MoE experts from an SSD store instead of holding them resident, so a checkpoint bigger than RAM can still run"; a budget in bytes with the least-used experts evicted; it warns that prefill must then be done in chunks | `mlx_vlm/moe_offload.py:1-13` |
| AbstractCore | The Qwen4 architecture's large tables are read from disk on demand, 4,096 rows kept in memory | `abstractcore/providers/mlx_qwen4.py:1`, `:277` |
| llama.cpp | Maps model files into memory instead of copying them | general knowledge, not re-read for this item |

Cost of owning: a tool to re-pack model files, an eviction policy, chunked prefill, and one patch per
architecture.

### 6. Quantization formats

What it is: quantization stores a model's weights with fewer bits, to fit memory. Each engine has its own file
formats for it, and a model must be converted for each.

| Who | Formats |
|---|---|
| MLX (mlx-lm, mlx-vlm) | 4, 5, 6 and 8 bits in safetensors files |
| llama.cpp | GGUF, 2 to 8 bits |
| mistral.rs | Its own (UQFF), quantization at load time, GGUF, and several others (its README) |
| Model makers | Liquid also publishes FP8 and NVFP4 files for LFM3 |

One fact that matters for speaking models: the sound parts do not survive strong quantization. In the MLX port
of LFM3-Audio, the part that chooses the sound codes agrees with the full-precision model 68% of the time at 4
bits and 91% at 8 bits (the port's README, measured by that project on an M3 Ultra); both that port and
mistral.rs keep the sound parts at full precision. Cost of owning: converters, a decision between a format of
our own (people must convert) and following MLX's and GGUF's (we follow their changes), and a test for every
pair of model and format.

## Why "designed in, not bolted on"

The six interact. A rejected guess (2) must undo the cache (3, 4). Several conversations (1) multiply the cache
and compete with expert loading (5). A stop at one piece of speech (1353) must leave all of them consistent.
An engine that adds them one after the other meets these interactions late; that is the history of the existing
engines, visible in the size of their cache and loop code (3,834 and 4,078 lines in mlx-vlm).

## Routes

| Route | For | Against |
|---|---|---|
| 1. Keep using the features of the engines we have (today) | All six exist and are maintained by others. | We get them at upstream's pace and shape; the speech loop has none of them yet. |
| 2. Own only what a measurement shows is missing (for example batching or prompt caching for speaking models) | Smallest thing that removes a real limit; can live as a contribution upstream. | Still code in someone else's engine. |
| 3. Own all six in a universal engine | One design, the same on every vendor. | The largest cost in the whole track; years of others' work to match before any gain. |

## Scope

### In scope

- The list, the evidence and the costs.
- The measurements that would show a real limit.

### Out of scope

- Implementing any of them.
- Memory competition between two different models (root backlog 0991, 1158).

## Acceptance criteria

- [ ] For LFM3-Omni on the mlx-vlm route, measured on the operator's Apple machine: tokens and speech pieces per
      second alone and with a second conversation running; memory per token of conversation; time saved by
      prompt caching on the second turn.
- [ ] Each of the six features has a line "enough today / limit hit" with the number that says so.
- [ ] If a limit is hit: a note on whether it can be fixed upstream, before route 2 or 3 is considered.

## Receipts

- Files and lines cited in the tables (abstractcore `f5cf410f`; mlx-lm 0.32.2 and mlx-vlm 0.7.12 in
  `untracked/lfm3/env`).
- Read 2026-12-01: https://github.com/ggml-org/llama.cpp (`tools/server/README.md`),
  https://github.com/EricLBuehler/mistral.rs (README), the mlx-vlm LFM3-Audio README at tag v0.7.11.
- Real run of 2026-11-30: `untracked/lfm3/ground-truth/out/mlx-1.7B.log` (12,288 bytes per token).
