# 1356 — Universal engine: what we may have forgotten (open questions, each with the evidence that would answer it)

> Package: abstractframework (idea; touches abstractcore, abstractgateway, the installers and the apps)
> Type: task
> Created: 2026-12-01
> Priority: low
> Labels: universal-engine, idea, open-questions, distribution, on-device, security, not-started

## Summary

PROPOSED, an idea kept for later. The discussion of a universal engine (1350) concentrated on models and
graphics processors. This item lists what was not discussed and would decide the real cost: how the engine
reaches a person's machine, how it is tested on three vendors, phones and browsers, the alternatives nobody
compared, heat and battery, the safety of loading files from the internet, what the gateway needs to manage
memory, and how a program written against AbstractCore keeps working. Each entry is a question with the
evidence that would answer it. None is answered here.

## Why

Operator, 2026-12-01: "add all the options discussed + those we might have forgotten".

## Current code reality (audited 2026-12-01)

Facts that make these questions real rather than theoretical.

- **Distribution is already hard for one compiled engine.** The root installer pins the Apple build of
  llama.cpp's Python package at 0.3.28 "because the 0.3.32-0.3.36 Metal wheels fail zip CRC checks", takes a
  different build for processor-only Linux, and swaps in an NVIDIA build that must match both the driver and the
  CUDA version PyTorch brought (`scripts/install.sh:207-242`).
- **Models run in a separate process managed by the gateway**, which unloads them after 60 idle minutes by
  default (`abstractgateway/src/abstractgateway/runtime_config.py:1149-1157`). AbstractCore keeps the list of
  what is loaded for three kinds of engine only: `BACKENDS = ("mlx", "huggingface", "embeddings")`
  (`abstractcore/providers/process_residency.py:25`). AbstractVoice's engines keep their own separate list.
- **The engine boundary is already moving upstream.** The copy of mlx-vlm in `untracked/lfm3/env` (0.7.12 on
  2026-12-01) offers `--output-modality` image, video, 3d and audio (`mlx_vlm/generate/dispatch.py`) and has
  model folders named `flux2`, `flux3`, `qwen_image`, `z_image`: a language-and-vision engine that also
  generates images, next to mlx-gen which does the same for AbstractVision.
- **Phones.** Third-party phone builds of LFM3-Omni exist; one reports the first sound 2.0 to 2.2 s after the end
  of a question on a recent Android phone (https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT, read
  2026-11-30).
- **Checks before a push run on the operator's machine**, not on a shared service with three kinds of graphics
  processors (ADR 0050; root backlog 1116).

## The questions

### Getting it onto machines

1. **How many compiled packages, and who builds them?** One per system and processor at least; more if NVIDIA
   and AMD builds differ, as llama.cpp's do. *Evidence needed:* the list of targets the framework supports
   today (macOS, Linux, Windows; Apple, NVIDIA, processor only), the size of each package, and where they would
   be built and signed.
2. **Three packages or one?** `mlx-lang`, `nvidia-lang`, `amd-lang` could be three packages or one package with
   three builds. The ruling against "vendor specific package" was about model makers (LFM, Qwen, FLUX), not
   graphics vendors. *Evidence needed:* the operator's reading of his own ruling for this case.
3. **Can the apps embed it?** The Mac, iPhone and Watch apps are built with Apple's tools and distributed under
   Apple's rules. *Evidence needed:* whether a Rust library can be linked and shipped there, against MLX Swift,
   which is official.

### Testing

4. **Where do tests run on three vendors?** We have an Apple machine and one NVIDIA machine, no AMD (1352).
   *Evidence needed:* a place to run the same tests on all three at each change, and its cost.
5. **Do the three give the same answers?** Small numeric differences between graphics processors change which
   token wins when two are close; the MLX port of LFM3 notes that reading a sound file with 16-bit rounding "can
   flip a near-tied token". *Evidence needed:* a definition of "same" (identical words on greedy decoding? a
   tolerance?) and a test for it.

### Other targets and alternatives nobody compared

6. **Phones, watch, browser.** llama.cpp builds for WebGPU and browsers; burn and candle run in a browser; MLX
   Swift serves Apple devices. *Evidence needed:* which models fit which device (LFM3-Omni at 4 bits is about
   2.1 GB), and whether on-device is wanted at all, given that the apps talk to a gateway today.
7. **ONNX Runtime and Core ML.** Both are vendor-neutral ways to run a model exported once. Liquid publishes
   ONNX exports of the four LFM3 models; its own notes say they do not cover streaming speech. The runner Liquid
   provides is a maker's package and excluded by ruling, but ONNX Runtime itself is not. *Evidence needed:* one
   trial of an exported LFM3 model on ONNX Runtime with our own loop, on the two machines.
8. **Compiling models instead of writing them.** MLC-LLM compiles one model definition for Apple, NVIDIA, AMD,
   phones and browsers (1352). *Evidence needed:* whether it can express a model that speaks, which nobody
   checked.
9. **Which engine generates images on Apple in two years:** mlx-gen, or mlx-vlm, which now does it too (see
   above)? This decides whether route C of 1350 (one engine for every generative model) is our idea or already
   happening upstream. *Evidence needed:* a comparison of the two on one image model.

### Running it

10. **Memory accounting.** A new engine must report what it has loaded to the same list as the others, or the
    rule "one model at a time" on a small machine cannot hold (root backlog 0991 and 1158). *Evidence needed:*
    the fields that list requires, and a check that an engine in another language can fill them.
11. **Heat, battery, noise.** Speech is generated about nine times faster than it is spoken (the MLX port's
    figures), so the processor could rest most of the time, or be kept busy by a careless loop. *Evidence
    needed:* watts and temperature during a ten-minute spoken conversation, per engine.
12. **What the engine tells us.** The console and the run records show tokens per second, time to first token
    and cache reuse today. *Evidence needed:* the exact list of numbers read by the gateway and the apps, so
    clause 10 of the contract (1353) is complete.
13. **Windows.** MLX publishes Windows packages (PyPI, `mlx` 0.32.5, 2026-11-25); the framework installs on
    Windows. What AMD's own libraries offer on Windows was not checked. *Evidence needed:* what "AMD" means there
    (its own libraries, or Vulkan), and whether Windows is in scope at all.

### Safety

14. **Files from the internet.** Three risks exist whatever the language: code shipped in a model repository
    (never run), weight files in formats that can carry code (accept only the safetensors and GGUF formats), and
    chat templates, which are small programs the engine executes. A fourth is specific to compiled readers: a
    malformed file crashing or corrupting the reader. *Evidence needed:* a list of what the engine parses, and
    tests with damaged files for each.
15. **The weights' licence at load time.** Should an engine know and show the licence of what it loads, or is
    that only the catalogue's job, as today? *Evidence needed:* a decision, not a measurement.

### Living with what exists

16. **LM Studio and hosted services stay.** They are outside any engine of ours. *Evidence needed:* confirmation
    that the contract of 1353 is checked at AbstractCore's provider level, so they are held to the same
    promises where they apply.
17. **Who parses tool calls and reasoning?** AbstractCore does it today above the engines, from its own tables.
    mistral.rs does its own, with its own agent loop. *Evidence needed:* if an engine is adopted, can its
    parsing and agent features be switched off so there is one owner?
18. **Never break a program.** A program names a capability; the engine is a setting. *Evidence needed:* a rule
    for switching a model from one engine to another: the old path stays until the new one gives the same
    answers on a fixed set of requests, and the switch is one setting that can be reversed.
19. **Disk.** The same model in MLX format and in GGUF is two downloads. *Evidence needed:* whether a new engine
    reads the files people already have, or needs a third copy.
20. **Who maintains it, and for how long.** *Evidence needed:* hours per month the existing small ports cost us
    (`abstractcore/providers/mlx_hy_v3.py`, `abstractvoice/qwen3_tts/mlx/`), as the only measured base rate.
21. **Fine-tuning.** mlx-lm and mistral.rs can adapt a model with small added weights (LoRA). Nobody asked
    whether a universal engine must. *Evidence needed:* a yes or no from the operator.

## Routes

This item has no routes of its own. Each question, once answered, changes the cost of a route in 1350, 1351
or 1352. Questions 2, 15 and 21 are for the operator; the others need a trial or a count.

## Scope

### In scope

- Keeping the list, and adding to it when a new question appears.
- Recording each answer here with its evidence.

### Out of scope

- Answering by argument. An entry is closed by a measurement, a count, a source or an operator ruling.

## Acceptance criteria

- [ ] Every question has an answer with its evidence, or is marked "not needed" with the reason.
- [ ] The answers that change a route's cost are copied into 1350, 1351 or 1352.
- [ ] Before the gate of 1357 is evaluated, at least questions 1, 4, 10 and 18 are answered: they are the ones
      that can make the idea unaffordable whatever the engine's merits.

## Receipts

- Root `scripts/install.sh:207-242`; abstractgateway `e17439c7` (`runtime_config.py:1149-1157`); abstractcore
  `f5cf410f` (`providers/process_residency.py:25`).
- Read 2026-12-01: https://pypi.org/project/mlx/ (packages per system),
  https://github.com/ggml-org/llama.cpp (`docs/build.md`), https://github.com/mlc-ai/mlc-llm (README).
- From the LFM3 findings of 2026-11-30 (`untracked/lfm3/findings/1-lfm3-facts.md`): Liquid's ONNX exports and
  their stated limits; the phone builds.
