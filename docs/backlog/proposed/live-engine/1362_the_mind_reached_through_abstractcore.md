# 1362 — The mind through AbstractCore: any model, local or remote, without the engine marrying a provider

> Package: abstractengine (a local repository, not published); abstractcore (read only here)
> Type: task
> Created: 2026-12-02
> Priority: normal
> Labels: live-engine, routing, abstractcore, providers, seam, streaming, cancel, not-started

## Summary

PROPOSED. The MIND (1359) answers the questions the front model routes to it. The owner wants it customisable, with
a local default he named in his own words ("the qwen flash next"; the exact model and size are his to confirm,
1369). AbstractCore already abstracts providers (local engines and hosted services) behind one call, with streaming
and a cancel signal. This item weighs how the Rust engine would reach a mind through that abstraction, so that the
engine itself marries no provider: the seams possible between a Rust engine and a Python framework, what each costs,
how the mind's text streams back, and how it is cancelled.

## Why

Owner, 2026-12-02: "[…] and then route the question to a higher-end model (locally, that would be the qwen flash next,
but of course, this should be customizable)." Standing rules (`abstractengine/docs/DESIGN.md:21-29`): "Never a
vendor's package", "Rust wherever possible. Python only where a dependency truly requires it", settings as flags or
files. The framework's own ruling, recorded in the universal-engine track: "what i do not want is vendor specific
package (eg one for lfm, one for qwen, one for flux, one for xxx)".

AbstractCore is where the framework already keeps any model, local or remote, behind one call: duplicating it inside the engine
would make a second provider layer that drifts from the first.

## Current code reality (audited 2026-12-02, abstractengine `450803d`, abstractcore `b0ea074f`)

- **Engine side.** No mind role (1359). A local text model can already be driven from Rust: `TextModel` writes a
  conversation's answer piece by piece through llama.cpp and stops between two tokens
  (`crates/abstractengine-llama/src/text.rs:97-160, :245`); measured: `write` returned 0.003 to 0.004 ms after a stop
  was asked, 8 of 8 (`untracked/lane7/notes.md`, "Round 3", `w/stop-l17.jsonl`). It reaches GGUF files only.
- **The engine's planned outward seams** (none built): "a local WebSocket server speaking the OpenAI realtime event
  names, and a Python binding so AbstractCore can use the engine as one of its routes" (`docs/DESIGN.md:90-91`;
  `untracked/ARCHITECTURE-2.md:526`, lane 8 "Later").
- **AbstractCore side** (read only): `create_llm(provider, model)` (`abstractcore/core/factory.py:10`) over local
  engines (MLX, llama.cpp-backed servers, Ollama, LM Studio, vLLM, Hugging Face) and hosted services (the files under
  `abstractcore/providers/`). Cancel: a host passes `cancel_event`; providers that support it stop at the next token,
  and the base stream loop checks it between chunks for every provider (`abstractcore/providers/generation_cancel.py:1-30`).
  Its server exposes `POST /v1/chat/completions` and `/v1/responses` (`abstractcore/server/app.py:10186`, `:8854-8855`).
- **Measured cost of a local mind beside the front model** (in progress, `untracked/lane7/notes.md`, "Round 3"):
  Qwen3.5-4B as a writer, first sentence p50 337 ms on a whole conversation as text, peak memory 4.63 GB for the run
  (writer and a 1.7B judge loaded); LFM3-1.7B as the writer 167 ms, 2.72 GB for the same pair; the front model alone
  2.75 GB. Those runs did not load the writer beside the front model, and kept no cache between calls.

## The seams, and what each costs

| Seam | How the mind is reached | For | Against |
|---|---|---|---|
| A. The engine calls AbstractCore's server | The engine streams `/v1/chat/completions` from an AbstractCore server the user runs; closing the stream cancels | No provider code in the engine; every AbstractCore provider at once; Rust stays Rust | A Python process must be running; one HTTP hop per routed turn; the engine depends on a server's address (a flag) |
| B. A Python binding of the engine; Python drives | AbstractCore (or the gateway) loads the engine as a library and calls the mind in-process | One process; AbstractCore owns the mind entirely | The live loop's timing then shares a process with Python; the binding is new code to keep in step |
| C. The engine as a local realtime server; a client drives | The engine speaks the OpenAI realtime event names; the gateway or an app routes to the mind | A known vocabulary; apps can speak to the engine directly | The realtime events carry no "route to a mind" notion; routing would live in every client |
| D. The engine runs the mind itself through llama.cpp | `TextModel` with a GGUF file | No second process; measured stop within one token | Local GGUF only; a second provider layer beside AbstractCore; remote minds impossible |

D exists in pieces today and may serve as the first local experiment; A or B is what keeps "any model, local or
remote" in one place. The choice is an ADR if the track is promoted.

## Streaming and cancel (proposed)

- The mind's text arrives as it is written; sentences are handed to the front model as each one ends (1363).
- A cancel reaches the mind within one token where its provider supports it, within one chunk otherwise (the
  AbstractCore contract above); a request that cannot be interrupted is said so in the record, never hidden.
- The mind's thinking, if its model writes any, is kept in the ledger and never spoken.

## Scope

### In scope

- The seam choice and its cost; streaming; cancel; the mind chosen by a configuration file or flag.

### Out of scope

- Choosing the default model (1369). Speaking the answer (1363). Any change to AbstractCore: if a seam needs one, it
  is raised as AbstractCore's own item.

## Acceptance criteria

- [ ] An ADR records the chosen seam and why the others were not chosen.
- [ ] The mind can be switched between a local model and a remote one by configuration alone, with no code change,
      and the record names the provider and model of each routed turn.
- [ ] Measured on the operator's Mac: the time from the route to the mind's first sentence, local and remote, median
      and 90th centile, with the machine's load printed.
- [ ] A cancel sent while the mind writes stops it within the documented bound for that provider, shown by a test
      that goes red when the cancel is removed.

## Receipts

- `abstractengine/crates/abstractengine-llama/src/text.rs`; `abstractengine/docs/DESIGN.md:90-91`.
- `abstractcore/core/factory.py`, `abstractcore/providers/generation_cancel.py`, `abstractcore/server/app.py`.
- `abstractengine/untracked/lane7/notes.md` ("Round 3"; in progress).
- Root item [1353](../universal-engine/1353_engine_contract_between_abstractcore_and_a_speaking_model_engine.md).
