# 1352 — Universal engine: one engine per vendor, one portable backend, or an existing portable layer underneath

> Package: abstractframework (idea; a future engine)
> Type: task
> Created: 2026-12-01
> Priority: low
> Labels: universal-engine, idea, portability, mlx, cuda, rocm, vulkan, not-started

## Summary

PROPOSED, an idea kept for later. The operator's goal is "a universal engine and abstraction that would work
the same across mlx, nvidia and amd", with three faces: `mlx-lang`, `nvidia-lang`, `amd-lang`. A "backend" is the
part of an engine that runs the mathematics on one kind of graphics processor. This item records the ways to
reach three vendors, what each costs in code, tests and machines, and what is true about each on 2026-12-01.
No AMD graphics processor is available for testing today; the item says what would be needed.

## Why

Operator, 2026-12-01: "which would have nvidia-lang and amd-lang to get full portabilities" and "work the same
across mlx, nvidia and amd". Earlier: "would we have then build a nvidia-lang and amd-lang for instance? using
the asame abstractions?"

## Current code reality (facts read 2026-12-01)

**In the framework**

- On Apple, AbstractCore runs language models with MLX through mlx-lm and mlx-vlm (`abstractcore/providers/
  mlx_provider.py`). On NVIDIA it uses Transformers, vLLM or llama.cpp; no MLX.
- AbstractVision does the same split for images: mlx-gen on Apple, Diffusers on NVIDIA. Its own file says
  "MLX-Gen is Apple-first and AbstractCore never routes it on CUDA hosts" (`abstractvision/pyproject.toml`,
  comment above the NVIDIA profile).
- The root installer already chooses a different llama.cpp build per machine: Apple Metal, processor only, or
  an NVIDIA build matched to the installed driver (`scripts/install.sh:230-242`).
- Machines available for tests: an Apple M5 Max, and a Linux machine with an NVIDIA Quadro RTX 5000 (a card of
  NVIDIA's "Turing" generation with 16 GB, by its public specification; not re-checked on the machine). No AMD
  graphics processor.

**Outside**

| Fact | Source |
|---|---|
| MLX is not Apple-only any more. "MLX has a CUDA backend which you can install with: pip install mlx[cuda12]" (or `cuda13`); it needs an NVIDIA card of generation "SM 7.5" or newer, driver 550.54.14 or newer, and a recent Linux. The packages `mlx-cuda-12` and `mlx-cuda-13` are at 0.32.5 (2026-11-25), the same version as MLX for Apple. There is also a processor-only Linux build, and Windows packages. No AMD graphics backend is mentioned. | https://github.com/ml-explore/mlx (`docs/src/install.rst`), https://pypi.org/project/mlx-cuda-13/ |
| llama.cpp builds for: Apple Metal, NVIDIA CUDA, AMD through ROCm (called HIP in its guide), a second experimental AMD backend (HRX) for recent Radeon cards, Vulkan (Windows, Linux, Mac), Intel (SYCL), OpenCL for phones, and WebGPU, including in a browser. MIT. | https://github.com/ggml-org/llama.cpp (`docs/build.md`) |
| burn's compute layer, CubeCL: "Write kernels once in Rust, run on CUDA, ROCm, Metal, Vulkan and WebGPU." MIT or Apache-2.0. | https://github.com/tracel-ai/burn (README) |
| MLC-LLM takes another way: it compiles each model for each target. Its table lists AMD (Vulkan, ROCm), NVIDIA (Vulkan, CUDA), Apple (Metal), browsers (WebGPU) and phones. Apache-2.0. | https://github.com/mlc-ai/mlc-llm (README) |
| mistral.rs lists NVIDIA and Apple Metal. No AMD on the pages read. | https://github.com/EricLBuehler/mistral.rs (README) |
| `wgpu` 30.0.2 (2026-11-12), MIT or Apache-2.0, is the Rust library for the portable graphics interface (Vulkan, Metal, DirectX, WebGPU). | https://crates.io/crates/wgpu |

**Not verified**

- How complete and how fast MLX's NVIDIA build is compared with MLX on Apple, and whether mlx-lm and mlx-vlm
  run unchanged on it. The Quadro RTX 5000 meets the stated requirement on paper only.
- The speed of any Vulkan or WebGPU backend against the vendor's own libraries, for the models we use.
- Whether results are the same, number for number, across backends of any of these projects.

## Routes

| Route | What it is | Kernels to write and keep | Tests and machines | Main unknown |
|---|---|---|---|---|
| 1. One engine per vendor, one abstraction | `mlx-lang` on MLX, `nvidia-lang` on NVIDIA's libraries, `amd-lang` on AMD's (ROCm). Three implementations behind the interface of 1353. | None if each sits on a vendor library; but three sets of model code unless the tensor library is shared. | Every model, every feature, three times. Three machines. | Keeping three implementations giving the same answers. |
| 2. One portable backend | One implementation on Vulkan or WebGPU (through `wgpu`, or burn's CubeCL), running on all three vendors and in a browser. | All of them: attention, convolutions, quantized products, sound transforms. Or adopt burn's. | One code path; still three machines to prove it. | Speed against MLX and CUDA; memory behaviour on Apple. |
| 3. llama.cpp's layer underneath | Use ggml, the library under llama.cpp, as the portable layer; our engine or our additions go on top or upstream. | None: they exist for all three vendors. | llama.cpp's own tests plus ours. | We work in C++ and in its file format (GGUF), at its pace. |
| 4. MLX on two vendors | Keep MLX (and so mlx-lm and mlx-vlm) on Apple and on NVIDIA through MLX's own CUDA backend. AMD stays unsolved or goes through llama.cpp. | None. | The same code on two machines. | Whether MLX's NVIDIA build is good enough. Cheapest to find out: one afternoon on the Linux machine. |
| 5. Adopt an engine that already spans vendors | mistral.rs (NVIDIA, Apple) or llama.cpp everywhere. | None. | Ours for what we use. | What it lacks for speech and for AMD (1351). |

Route 1 is the operator's naming taken literally. Routes 2 to 5 would give the same three names to one or two
underlying pieces. Which is best is a measurement question, not a design one.

## What an AMD test needs

- A Linux machine with a Radeon card that AMD's ROCm supports (llama.cpp's guide names "HIP-supported AMD GPUs"
  and, for its experimental backend, the RDNA3, RDNA3.5 and RDNA4 families), or a rented one.
- For Vulkan only, any of the three vendors' cards can run the tests, including the two machines we have; this
  proves the portable path, not AMD's own libraries.
- Until such a machine exists, anything said about `amd-lang` is read from documentation.

## Scope

### In scope

- The ways to reach three vendors, with their costs and unknowns.
- What must be measured before choosing.

### Out of scope

- The language of the engine (1351) and its interface (1353).
- Phones, watches and browsers as targets: listed as open questions in 1356.

## Acceptance criteria

- [ ] MLX's NVIDIA build has been tried on the Linux machine with one text model through mlx-lm and one through
      mlx-vlm: does it load, tokens per second against llama.cpp on the same card, memory. Recorded here.
- [ ] One model has been run on the same NVIDIA card through CUDA and through Vulkan (llama.cpp can do both):
      the speed ratio is recorded, as the first evidence for or against route 2.
- [ ] An AMD machine has been named (owned or rented), or `amd-lang` is explicitly left as "by documentation
      only".
- [ ] A route is chosen with those numbers, or the question is closed.

## Receipts

- Pages read on 2026-12-01 (addresses in the table above).
- Root `scripts/install.sh:195-242` (how the installer picks a llama.cpp build per machine today).
