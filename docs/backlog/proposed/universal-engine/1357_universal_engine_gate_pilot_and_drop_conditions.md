# 1357 — Universal engine: the gate to start, the cheapest pilot, and the conditions to drop the idea

> Package: abstractframework (operator decision)
> Type: task
> Created: 2026-12-01
> Priority: low
> Labels: universal-engine, idea, decision-gate, pilot, measurements, not-started

## Summary

OPERATOR DECISION GATE (never assignable): whether the universal engine of 1350 is ever started. This item
states the conditions under which it should be, in numbers that can be measured on the operator's own machines;
the cheapest trials that would test those conditions, ordered from one hour to five days; and the conditions
under which the idea should be dropped for good. The first proposal of an engine was made without any of these
measurements, and the review of 2026-11-30 said so plainly: "Nobody has measured the thing this is built for."
This gate exists so that does not happen twice.

## Why

Operator, 2026-12-01: "so keep track of the idea" and, for now, "let's go the simpler route with mlx-vlm". And
his question about the first proposal: "would that present a real value compared to mlx-lm and mlx-vlm? if so,
which? or was it just a dangerous stretch in proposal?"

A recorded idea with no test for "start" or "drop" is either started on enthusiasm or forgotten. Both happened
around this subject within two days.

## Current code reality (2026-12-01)

What is measured, and what is not.

- **Measured once, on the operator's Mac, through the existing engines** (`untracked/lfm3/ground-truth/out/`,
  2026-11-30): LFM3-1.7B writes 280 tokens a second through mlx-vlm (a second run gave 45, unexplained) and 232
  through llama.cpp; it reads 4,700 tokens a second; it keeps 12,288 bytes per token of conversation.
- **Measured by another project on another machine** (the MLX port's README, an M3 Ultra): LFM3-Audio at 8 bits
  writes 195 tokens and 114 pieces of speech a second; speech needs 12.5 pieces a second to play without gaps.
- **Not measured by anyone, on any of our machines:** the time from the end of a spoken question to the first
  sound; the same with a cascade that speaks the first sentence as soon as it is written; either of them while
  a second model is working; how long a stop takes; what share of the time is spent in Python.
- **Not tried:** mistral.rs, which by its own README already does most of what this track describes (1351);
  MLX's NVIDIA build on the Linux machine (1352).

## Conditions to start (all of them)

The numbers in brackets are proposals; the operator sets them.

1. **The LFM3 work on the mlx-vlm route has shipped**, and its numbers are on record: first sound, tokens and
   pieces of speech per second, memory, time to stop.
2. **A named limit has been hit, with a number.** One of:
   - speech falls under 12.5 pieces a second, or the first sound takes longer than [1 second], in real use;
   - a stop takes longer than one piece of speech;
   - the conversation's memory cannot be returned to the heard point without reading everything again;
   - a second conversation cannot be served at the same time when the operator needs it;
   - a speaking model the operator wants has been missing from mlx-vlm, llama.cpp and mistral.rs for more than
     [8 weeks];
   - NVIDIA or AMD cannot run a speaking model at all through the existing engines.
3. **The limit cannot be removed more cheaply**: not by a file of our own beside the existing engine (the
   pattern of `abstractcore/providers/mlx_hy_v3.py`), and not by a change the upstream project accepts within
   [8 weeks].
4. **"Adopt or write" has an answer from a trial**, not from a README (1351).
5. **The pilot below shows a gain** of at least [20 percent] on the number named in condition 2, or makes
   possible something the existing engines cannot do.
6. **The four questions of 1356 that can make it unaffordable are answered**: how it is distributed, where it is
   tested on three vendors, how it reports memory to the gateway, and how a program keeps working.
7. **Someone owns it**, with hours named.

## The cheapest trials, in order

Each is stopped at its time limit. A later one is run only if the earlier ones leave a reason to.

| # | Trial | Time | What it answers |
|---|---|---|---|
| 1 | Profile one generation of a small and a large model through the Python path we use today: share of time in the mathematics against the code around it | 1 hour | Whether "Rust would be faster" can be true at all. If the code around the mathematics takes under [10 percent], it cannot. |
| 2 | Run mistral.rs on the Mac and on the NVIDIA machine with LFM3-Omni: does speech come out while it is made, can it be stopped between two pieces, first sound, memory | half a day | Whether the engine this track describes already exists. |
| 3 | Run MLX's NVIDIA build on the Linux machine with mlx-lm and mlx-vlm: does LFM3 load, speed against llama.cpp on the same card | half a day | Whether "the same engine on two vendors" already exists without new code. |
| 4 | The measurements the review asked for before any package: first sound three ways (one pass; a cascade that speaks sentence by sentence; today's path), the same while another model works, and what was really heard when an answer is cut | 1 to 2 days | The baseline every later number is compared with. Needed for the mlx-vlm route in any case. |
| 5 | The pilot: the LFM3 loop that writes and speaks, written once in the candidate style (for example Rust on MLX through its C interface), reusing the existing model code for everything else, compared on the same machine with the mlx-vlm route | 5 days at most | First sound, tokens and pieces per second alone and with a second conversation, memory, time to stop, lines owned, days spent. |

Trial 5 is the only one that writes new code, and it writes only the part the existing engines lack. If it
cannot be kept to five days by reusing the model code underneath, that fact is itself the answer to "how much
would you rewrite".

## Conditions to drop the idea for good (any one)

- Twelve months after the LFM3 work ships, no limit of condition 2 has been hit.
- Trial 2 succeeds: an existing engine passes the contract of 1353 on both machines. The idea then becomes
  "adopt it", a different and much smaller item.
- Trial 1 shows the code around the mathematics takes under [10 percent] of the time, and trial 5 shows a gain
  under [10 percent].
- mlx-vlm or llama.cpp ships, for speaking models, sound read while it arrives, speech decoded while it is made,
  and a stop between two pieces. The gap this idea started from is then closed upstream.
- For `amd-lang` alone: no AMD machine and no AMD user after [12 months]. Two vendors are then covered by what
  exists (MLX's NVIDIA build if trial 3 holds, llama.cpp otherwise).

When a drop condition is met, the track moves to `deprecated/` with the numbers that met it.

## Routes

| Route | When | What happens |
|---|---|---|
| Wait (today) | Conditions to start not met, none to drop met | Nothing is built. Trials 1 to 4 can be run whenever a machine is free; their results are recorded in the items they belong to. |
| Adopt | Trial 2 succeeds | A new item: use the existing engine through AbstractCore, under the contract of 1353. This track is closed. |
| Start small | Conditions 1 to 7 met | Route A of 1350 only (the part the others lack), behind the contract of 1353, on one vendor first. An ADR before code. |
| Drop | Any drop condition met | The track moves to `deprecated/`. |

## Scope

### In scope

- The conditions, the trials and their limits.
- Recording each trial's result with its commands.

### Out of scope

- Running the trials as part of this item being created: they wait for a free machine and an operator go.
- Any engine code beyond trial 5's loop, and that only after the gate.

## Acceptance criteria

- [ ] The operator has set the numbers in brackets, or accepted the proposed ones.
- [ ] Trials 1 to 3 have been run and their results recorded in 1351 and 1352 (about one working day in all).
- [ ] Trial 4's numbers exist (they are also needed by the LFM3 work).
- [ ] The operator's decision is recorded here as one of: wait, adopt, start small, drop, with the date and the
      numbers it rests on.

## Receipts

- Decision of 2026-12-01 (operator, quoted in "Why").
- `untracked/lfm3/REVIEW.md` (2026-11-30): "What you should be told plainly before deciding" and "The experiment
  to run before any package is created"; restated here as trial 4.
- `untracked/lfm3/ground-truth/out/mlx-1.7B.log`, `gguf-1.7B.log` (2026-11-30): the measured numbers above.
- The MLX port's own measurements: mlx-vlm, `mlx_vlm/models/lfm3_audio/README.md` at tag v0.7.11.
