# Universal Engine Proposed Track

Status of everything in this folder: PROPOSED. This is an idea kept for later, not planned work. Nothing here is
scheduled, and nothing here blocks the LFM3 work.

## The idea

One engine for the models that hear, see, reason and speak with a single set of weights, behind one abstraction
that behaves the same on Apple (MLX), NVIDIA and AMD graphics processors. The operator named its three faces
`mlx-lang`, `nvidia-lang` and `amd-lang`, and wants it written in Rust. An "engine" here means the program that
loads a model's weights and runs its mathematics; AbstractCore would call it, as it calls mlx-lm, mlx-vlm and
llama.cpp today.

The operator's words, 2026-12-01: "the goal would have been to have a universal engine and abstraction that
would work the same across mlx, nvidia and amd while being designed for those modern (crazy) models that are
probably gonna do more and more... so keep track of the idea and use all information at your disposal".

## Why it is recorded and not started

A first, much smaller version of this idea was proposed on 2026-11-30 inside the design for the LFM3 models (a
Python package on MLX holding LFM3 only). A review the same day found it over-built for what it delivered: the
framework already has a smaller way to add one architecture, and the existing engines already carry most of
what was to be rewritten. Item [1350](1350_universal_engine_idea_scope_and_history.md) records that history.

On 2026-12-01 the operator decided two things:

1. Keep the larger idea on record (this track).
2. "but for the moment, let's go the simpler route with mlx-vlm and try to make it as clean architecturally as
   possible, while enabling ALL functionalities of lfm3, including live speach/interruption etc."

So the LFM3 work goes through mlx-vlm. This track only keeps the idea, the options, the evidence and the
conditions under which it would be worth starting.

## Rulings that frame the idea (verbatim)

- "mlx-vlm is acceptable, so is llama.cpp. what i do not want is vendor specific package (eg one for lfm, one
  for qwen, one for flux, one for xxx). i still consider mlx-lm, mlx-vlm and llama.cpp as 'low level'"
- On "AbstractCore is the abstraction; the mathematics of one maker's architecture does not belong in it":
  "that i agree".
- "we divided the plugin (modality) per package.. without predicting that a single model would start doing
  everything (i find that crazy)"
- 2026-11-30: "we do not want to have vendor dependencies and we want our code to remain fully MIT/Apache/BSD,
  so we only accept low level libraries and build on top of it."

## Map of the items

| Item | The one question it answers |
|---|---|
| [1350](1350_universal_engine_idea_scope_and_history.md) | What is the idea, what would it solve and not solve, how far should it reach, and what does each reach mean for AbstractCore, AbstractVoice, AbstractMusic, AbstractVision and mlx-gen? Includes the history of the first proposal and the operator's own questions with short answers. |
| [1351](1351_universal_engine_language_and_bindings.md) | Rust, Python, Swift or C++? What is true today about driving MLX from Rust, about the Rust engines that exist, and is adopting one better than writing one? |
| [1352](1352_universal_engine_backends_and_portability.md) | One engine per vendor, one portable backend, or an existing portable layer underneath? What does each cost in code, tests and machines? |
| [1353](1353_engine_contract_between_abstractcore_and_a_speaking_model_engine.md) | What is the small interface between AbstractCore and any such engine? Usable today: it is also the contract the mlx-vlm route must meet. |
| [1354](1354_universal_engine_performance_features_to_design_in.md) | Which performance features must be designed in from the start, who has each today, and what would owning it cost? |
| [1355](1355_universal_engine_model_coverage_and_maintenance.md) | What does each new model architecture cost in such an engine, and who carries that cost today? |
| [1356](1356_universal_engine_open_questions.md) | What have we probably forgotten? Open questions, each with the evidence that would answer it. |
| [1357](1357_universal_engine_gate_pilot_and_drop_conditions.md) | Operator decision gate: the measurable conditions to start, the cheapest pilot, and the conditions to drop the idea for good. |

Reading order: 1350, then 1357. The others are reference for whoever picks the idea up.

## Decision gates

Nothing in this track starts before the gate in 1357 is passed. In short:

1. The LFM3 work on the mlx-vlm route is finished and measured (first sound, tokens and speech frames per
   second, memory).
2. A named limit of the existing engines has been hit that cannot be fixed by a small file in the framework or
   by a change accepted upstream.
3. A pilot of a few days shows a measurable gain on the operator's own machines.
4. The question "adopt an existing engine or write one" (1351) has an answer backed by a trial, not by a README.

If, twelve months after the LFM3 work ships, none of the limits in 1357 has been hit, the track moves to
`deprecated/`.

## Non-goals

- No work on LFM3 itself: that is the mlx-vlm route, designed separately.
- No change to AbstractCore, AbstractVoice, AbstractVision, AbstractMusic or mlx-gen is proposed here.
- No advocacy. The first proposal recommended a package and the review found it over-built; these items are
  written so a later reader can judge, not relive either position.

## Sources

- The design note and its review, in scratch (may be deleted; the facts used are restated in the items):
  `untracked/lfm3/DESIGN.md`, `untracked/lfm3/REVIEW.md`, `untracked/lfm3/findings/`.
- Code audited on 2026-12-01: root `main` 46a6972, abstractcore `f5cf410f` (2.41.0), abstractvoice `0ad8689`
  (0.21.1), abstractvision `2144578`, mlx-gen `689119ae` (0.41.0).
- Web facts were fetched on 2026-12-01 from the projects' own repositories and package registries; each item
  gives the address next to the fact and marks what could not be verified.
