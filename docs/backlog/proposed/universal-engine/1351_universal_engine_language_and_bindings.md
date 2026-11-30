# 1351 — Universal engine: Rust, Python, Swift or C++, and whether to adopt an existing Rust engine

> Package: abstractframework (idea; a future engine and abstractcore's provider for it)
> Type: task
> Created: 2026-12-01
> Priority: low
> Labels: universal-engine, idea, rust, bindings, mlx, not-started

## Summary

PROPOSED, an idea kept for later. The operator wants the universal engine (1350) in Rust. This item records
what is true on 2026-12-01 about writing such an engine in Rust: how MLX can be driven from Rust, which Rust
engines already exist, how AbstractCore (Python) would still call it, and what the claims "faster" and "more
secure" rest on. Every fact below was read that day in the project's own repository or package registry.
The most important finding: a Rust engine that claims the whole LFM3 family, speech included, on NVIDIA and
Apple already exists. Whether to adopt it or write our own is the first question to settle.

## Why

Operator, 2026-12-01: "mlx-lang, that i would like in rust". Earlier, about the first proposal: "and you rewrite
it entirely, why not in rust then, to be more performant and secured than python?" and "would it truly be
optimized for mlx? would you at least use mlx or not even?"

Ruling that bounds the choice: "mlx-vlm is acceptable, so is llama.cpp. what i do not want is vendor specific
package (eg one for lfm, one for qwen, one for flux, one for xxx)."

## Current code reality (facts read 2026-12-01)

**Driving MLX from another language**

| Fact | Source |
|---|---|
| MLX itself offers C++, C and Swift interfaces besides Python: "fully featured C++, C, and Swift APIs". | https://github.com/ml-explore/mlx (README) |
| The C interface, MLX C, is an official project of the MLX team, MIT, version 0.8.0 in its build file. It exists "as a bridge to bind other languages to MLX"; MLX Swift is built on it. | https://github.com/ml-explore/mlx-c (README, LICENSE, CMakeLists.txt) |
| There is no official Rust interface. The community one is `mlx-rs` 0.34.0 (released 2026-11-04), described on the registry as "Unofficial rust wrapper for Apple's mlx machine learning library", MIT or Apache-2.0, about 300,000 downloads in total. Its README says "Project is in active development". Its examples are a digit classifier and text generation with one Mistral model. It sits on `mlx-sys` 0.7.0 (2026-10-28), which wraps MLX C. | https://crates.io/crates/mlx-rs, https://github.com/oxiglade/mlx-rs |
| No Rust port of mlx-lm exists on the registry: the crate named `mlx-lm` is version 0.0.1 from 2025-10-04 with 767 downloads. | https://crates.io/crates/mlx-lm |

**Rust engines and libraries that exist**

| Project | What it is today | Source |
|---|---|---|
| candle 0.11.1 (2026-10-31), Hugging Face, MIT or Apache-2.0 | A small machine-learning library in Rust. Its README lists a processor backend, a CUDA backend and running in the browser (WASM), and many example models, among them Whisper (speech recognition), EnCodec (a sound codec) and Parler-TTS (speech). Kernels for Apple's Metal exist as a separate crate that mistral.rs uses. | https://github.com/huggingface/candle (README), https://crates.io/crates/candle-core |
| burn 0.22.1 (a 0.23 preview dated 2026-11-30), MIT or Apache-2.0 | A deep-learning framework in Rust. Its compute layer, CubeCL, states: "Write kernels once in Rust, run on CUDA, ROCm, Metal, Vulkan and WebGPU." It can import models in the ONNX exchange format. It is a framework, not a collection of ready language models. | https://github.com/tracel-ai/burn (README) |
| mistral.rs, MIT; 0.10.0 on its main branch, 0.9.5 on PyPI (2026-10-19), 0.8.1 on the Rust registry (2026-04-02) | A complete engine in Rust, built on candle 0.11.1, with a Python package made with PyO3. Its README claims: the LFM3 family ("speech input and output with LFM3-Audio, and combined text, image, video, and audio with LFM3-Omni"); "True multimodality: Text, vision, video, and audio, speech generation, image generation, and embeddings in one engine"; "Continuous batching support by default on all devices"; "CUDA with FlashAttention V2/V3, Metal, and multi-GPU"; prompt-prefix caching "including multimodal"; several quantization formats; tool calling with a grammar; the Qwen3.8-Flash-Next model. Its documentation says that for LFM3-Audio and LFM3-Omni "The audio encoder, audio projector, speech decoder, and codec stay at full precision". | https://github.com/EricLBuehler/mistral.rs (README, `Cargo.toml`), https://docs.mistralrs.dev/guides/models/model-family-notes/, https://pypi.org/project/mistralrs/ |
| `llama-cpp-2` 0.1.161 (2026-11-03) | Rust bindings to llama.cpp. | https://crates.io/crates/llama-cpp-2 |
| `tch` 0.27.0 (2026-11-10); `ort` 2.0.0-rc.15 (2026-10-19, no stable 2.0 yet) | Rust bindings to PyTorch's C++ library, and to ONNX Runtime. | https://crates.io/crates/tch, https://crates.io/crates/ort |

**Calling Rust from Python**

- PyO3 0.30.1 (2026-10-14) and its build tool maturin 1.16.0 (2026-10-29), both MIT or Apache-2.0, turn a Rust
  library into an ordinary Python package (https://crates.io/crates/pyo3, https://pypi.org/project/maturin/).
  mistral.rs is a working example: `pip install mistralrs`.
- So "in Rust" and "called by AbstractCore" are compatible. The price is one compiled package per system and
  processor, and per graphics vendor where the build differs (1356).

**Not verified**

- Which MLX version `mlx-rs` 0.34.0 wraps, how much of MLX it covers, and whether MLX's NVIDIA build can be
  reached through it.
- Anything about mistral.rs beyond its own text: whether its LFM3 speech arrives while it is made and can be
  stopped between two 80 ms pieces; its speed and memory on the operator's machines; whether it supports AMD
  (no mention of ROCm, Vulkan or AMD on the README or the page read); how many people maintain it (it is a
  personal repository).
- No benchmark was run by us for any of these.

## Routes

| Route | For | Against |
|---|---|---|
| 1. Our engine in Rust on MLX, through `mlx-rs` or directly on MLX C | Uses the vendor's own optimised mathematics on Apple. One language for the engine. MLX also has an NVIDIA build (1352). | The Rust wrapper is unofficial and young. Everything above the mathematics (models, caches, sampling, loading) is ours to write (1355). No AMD. |
| 2. Adopt mistral.rs: use it, contribute to it, or fork it | Already Rust, MIT, Python package, NVIDIA and Apple, and by its own account the LFM3 family with speech. Would make most of this track unnecessary. | One more engine with its own formats and pace. A personal project. Not built on MLX (it uses candle's own Metal kernels), so Apple speed is to be measured. Claims untested by us. AMD absent as far as read. |
| 3. Our engine in Rust on candle or burn | Rust all the way down. burn's compute layer claims the three vendors and the browser from one source. | We write every model ourselves. Speed against MLX and CUDA libraries unknown. candle's Apple support sits in a side crate. |
| 4. Stay in Python on MLX (today) | Nothing to build. Follows mlx-lm and mlx-vlm releases. | Python cost per token (unmeasured). Apple and, with MLX's NVIDIA build, NVIDIA; no AMD. |
| 5. Swift on MLX (MLX Swift, official) | The natural choice inside the iPhone, Watch and Mac apps. | Not callable from AbstractCore without a bridge. Apple only. |
| 6. C++ directly, by contributing to llama.cpp | The portable layer exists for every vendor (1352). No new engine. | We do not own the pace or the design. Its speech is not reachable from Python today. |

## What "faster" and "more secure" rest on

- **Speed.** A language model's time is spent in two places: the vendor's mathematics on the graphics processor
  (the same whatever language calls it), and the code around it that runs once per word produced. For a large
  model the first dominates. For a small, fast model the second may matter: LFM3-1.7B wrote 280 tokens a second
  (a token is a piece of a word) on the operator's Mac in one run through Python
  (`untracked/lfm3/ground-truth/out/mlx-1.7B.log`, 2026-11-30; a second run gave 45), which leaves about 3.5
  thousandths of a second per token for everything. How much of that is Python is NOT measured. A profile of one
  generation would answer it in an hour (1357).
- **Security.** Rust removes a class of memory errors in the code we write. It does not change the mathematics
  libraries underneath (MLX and CUDA are C++), nor the two real risks of running models: code shipped inside a
  model repository (never run it) and weight files in formats that can carry code (use the safetensors format,
  which cannot). See 1356.
- **Distribution.** A compiled engine removes Python packages from the install, and adds compiled packages to
  build and sign for every system (1356).

## Scope

### In scope

- The facts needed to choose a language and a way to call it from Python.
- The "adopt or write" question, stated with what would decide it.

### Out of scope

- The choice of graphics backends (1352) and the interface to AbstractCore (1353).
- Any trial of the projects named: that is the pilot of 1357.

## Acceptance criteria

- [ ] mistral.rs has been run on the operator's Apple machine and NVIDIA machine with LFM3-Omni: does speech come
      out while it is made, can it be stopped between two pieces, time to first sound, memory. Result recorded
      here with the commands.
- [ ] One generation with the current Python path has been profiled: share of time in the mathematics against
      the code around it, for a small model and a large one.
- [ ] `mlx-rs` has been tried on one real model (load, generate, stop): what worked, what was missing.
- [ ] A recommendation among routes 1 to 6 is written with those three results, or the question is closed.

## Receipts

- Registries and repositories read on 2026-12-01 (addresses in the tables above).
- The review's check of llama.cpp's Python package: the speech functions are declared
  (`llama_cpp/mtmd_cpp.py:105-151`, `:2136-2341` in llama-cpp-python 0.3.38) and no Python code uses them
  (`untracked/lfm3/REVIEW.md`, facts 13 and 14).
