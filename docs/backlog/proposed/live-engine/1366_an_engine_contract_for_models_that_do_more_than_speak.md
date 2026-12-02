# 1366 — A model contract for models that do more than speak: declared capabilities and typed pieces of output

> Package: abstractengine (a local repository, not published); abstractcore (the matching contract, root 1353)
> Type: task
> Created: 2026-12-02
> Priority: low
> Labels: live-engine, contract, capabilities, multimodal, interruption, portability, not-started

## Summary

PROPOSED. The engine's contract with a model (the `Backend` trait) was written around one model that hears and
speaks. The owner expects models that "also generate music or image or even video". This item proposes how the
contract would admit them without naming any model family: the backend DECLARES what it can take in and give out on
this machine; a reply is a stream of TYPED pieces (text, speech and tool call today; image, music, video later); each
kind of piece goes to a sink of its kind; and "stop" and "what was received" are defined per kind, since a picture is
not "heard" the way a sentence is. The same question is asked on the input side (seeing). Other engines (MLX) and
other machines (NVIDIA) stand behind the same contract. It must stay consistent with root item 1353, which writes the
promises AbstractCore needs from any engine.

## Why

Owner, 2026-12-02: "[…] making sure the engine is built on the proper abstractions, so it can accomodate other models
over time with that type of architecture and capabilities (quite possibly we may have models that also generate music
or image or even video)." The framework's ruling (universal-engine track): "what i do not want is vendor specific
package (eg one for lfm, one for qwen, one for flux, one for xxx)". A contract that names a model's modes or units is
how a vendor enters through the back door.

## Current code reality (audited 2026-12-02, abstractengine `450803d`; abstractcore `b0ea074f`)

- **Declared capabilities** (`crates/abstractengine-core/src/backend.rs:37-51`): `hears`, `sees`, `speaks`, input and
  output rates, `frame_samples` (80 ms for LFM3), `voices`; "Established by loading, never assumed from a name."
- **Pieces of a reply** (`backend.rs:128-137`): `Text`, `Speech { index, samples }`, `ToolCall`, `End`. No other kind.
- **Reply modes** (`backend.rs:116-125`): `Text`, `Speech`, `TextAndSpeech`, `Auto`, the last documented with
  llama.cpp's constant and a fact about LFM3-Omni and tools.
- **Where the shape of one model leaks** (`untracked/REVIEW-1.md`, M20 and "The contract"): rewindable memory
  (`snapshot`/`restore`, `decide(from)`), probabilities that need the model's scores, "heard" counted in frames, a
  voice per reply that the only backend refuses, one thread with no cancel of a call, and the half-duplex turn shape
  (`begin_turn`/`hear`/`end_turn`, then `start_reply`) that a model listening and speaking at once cannot sit behind.
  Some were addressed since (memory reports, `MemoryFull`); the shape remains.
- **Seeing** is not in the live loop: "Images and video in the live loop" are listed as not in the first build
  (`docs/DESIGN.md:169-171`), although LFM3-Omni can see.
- **Other engines**: only llama.cpp is implemented; mlx-vlm "through a small Python process if MLX proves worth it"
  is the design's later option (`docs/DESIGN.md:51-52`); llama.cpp runs on Apple, NVIDIA and AMD (`:43`), never tried
  on NVIDIA by this engine.
- **AbstractCore's abstractions**: capability protocols per modality (`VoiceCapability`, `AudioCapability`,
  `VisionCapability`, `MusicCapability`, `Scene3dCapability`, `CameraCapability`,
  `abstractcore/capabilities/types.py:239-629`), discovered as plugins; `generate_with_outputs` runs text generation
  then optional capability calls (`tts`, `t2i`, `t2m`, `t23d`; `abstractcore/core/interface.py:241-262`). Both assume a
  separate model per modality; neither has a stream of mixed pieces from one model. Root item
  [1353](../universal-engine/1353_engine_contract_between_abstractcore_and_a_speaking_model_engine.md) proposes
  that contract on AbstractCore's side ("produce pieces, in order ... later an image").

## Proposed

- **Capabilities, per direction and per kind**: inputs (text, sound, image, video) and outputs (text, speech, image,
  music, video), each yes or no with a reason, from the files and the machine; optional abilities (rewind the memory,
  return scores, listen while speaking) declared, never assumed.
- **Typed pieces**: one piece type per kind, each with its place in time or in order, and a common `End`. The loop
  forwards each kind to a sink of that kind (speaker, screen, file); a kind with no sink is refused at start, loudly.
- **Stop and "received", per kind**: speech: the samples played (today); text: the characters shown; an image or a
  clip: delivered whole or not at all, unless the sink reports partial display; music: the samples played, like
  speech. What enters the memory after a stop follows the same rule as for speech: only what was received.
- **No model words in the contract**: no mode named after a model, no frame unit, no special token; units are samples,
  milliseconds and pieces.

## Scope

### In scope

- The contract in plain words, its per-kind rules, and a table of which clauses each existing engine path meets.

### Out of scope

- Building image, music or video output; any engine other than llama.cpp; changing AbstractCore (1353 is its item).

## Acceptance criteria

- [ ] A written contract states capabilities per direction and kind, typed pieces, and per-kind stop and received
      rules, and names no model family, mode or unit of one model.
- [ ] The llama.cpp backend and the scripted backend meet it for text, speech and tool calls, shown by the existing
      suites; a test with a scripted backend producing an image piece shows the loop refusing it without a sink and
      forwarding it with one.
- [ ] Every leak listed in review 1, M20, is either removed or recorded as a declared optional ability.
- [ ] The contract and root 1353 are compared clause by clause and their differences are listed in both.

## Receipts

- `abstractengine/crates/abstractengine-core/src/backend.rs`; `abstractengine/docs/DESIGN.md:31-52, :169-171`.
- `abstractengine/untracked/REVIEW-1.md` (M20, "The contract").
- `abstractcore/capabilities/types.py`, `abstractcore/core/interface.py` (read only).
