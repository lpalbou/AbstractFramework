# 1359 — Roles in a live conversation: a FRONT that hears and speaks, a JUDGE for turn-taking, a MIND for hard questions

> Package: abstractengine (a local repository, not published)
> Type: task
> Created: 2026-12-02
> Priority: normal
> Labels: live-engine, architecture, roles, routing, contract, not-started

## Summary

PROPOSED. The abstraction the owner asks for, written as three roles a live conversation needs, each behind a small
interface: a FRONT model that hears, speaks, reacts fast and decides when to route; a JUDGE that makes the
turn-taking judgements from the words; a MIND that answers the hard questions. One model may hold several roles
(today LFM3-Omni-2B holds all three); which model holds which role is a setting, never a name in the code. This item
says what exists of each role, what each role's contract must promise, and what is out of scope. The routing
decision itself is 1360; the judge's measurement is 1365; the mind's connection is 1362.

## Why

Owner, 2026-12-02: "and we should do everything we can to improve our engine and handling of the model while making
sure the engine is built on the proper abstractions, so it can accomodate other models over time with that type of
architecture and capabilities […]". And: "THEN, maybe lfm3 can be uses for general undertanding and routing in those
dialogue, and if it needs better intelligence, to explain that it needs to think about it eg \"give me a few seconds
to think about it\", and then route the question to a higher-end model (locally, that would be the qwen flash next,
but of course, this should be customizable)."

Without named roles each new model enters the loop as a special case: a second `if` for the judge, a third for the
thinker. The rule "Never a vendor's package" (`abstractengine/docs/DESIGN.md:23-24`), with his clarification of
2026-11-30 against a "vendor specific package (eg one for lfm, one for qwen, one for flux, one for xxx)", applies
inside the engine too: the loop must not know which model holds a role.

## Current code reality (audited 2026-12-02, abstractengine `450803d`)

- **FRONT = the `Backend` trait** (`crates/abstractengine-core/src/backend.rs:241-386`): one loaded model, one memory;
  `hear`, `say`, `snapshot`/`restore`, `decide`/`decide_tool` (a forced choice on a copy of the memory),
  `start_reply`/`next_piece`/`stop`, `commit_heard`, and the later additions (`memory_report`,
  `write_interrupted_turn`, `write_tool_call`, `write_note_turn`). `Capabilities` says hears, sees, speaks, rates,
  voices (`:37-51`). One implementation over llama.cpp (`crates/abstractengine-llama/src/backend.rs`) and a scripted
  one for tests (`core/src/mock.rs`).
- **JUDGE = the `Judge` trait** (`crates/abstractengine-core/src/judge.rs:10-18`): words in, a choice among fixed
  answers with their probabilities out. A strategy in the prompt file that says `judge = "text"` is put to it instead
  of the front model (`conversation/listen.rs:910-919`); the loop refuses to start when the prompt file needs a judge
  and none is given (`conversation/mod.rs:220-232`). One implementation, `TextJudge` over llama.cpp
  (`crates/abstractengine-llama/src/judge.rs:508-616`). The shipped prompt file asks no strategy of it, and the
  terminal app builds its conversation without one (`crates/abstractengine-talk/src/main.rs:403`).
- **MIND: no role yet.** `TextModel` (`crates/abstractengine-llama/src/text.rs:97-160`) writes a conversation's answer
  one piece at a time, thinking marked by the model's own tokens, stoppable between two tokens. It is exported
  (`lib.rs:13, :19`) and used only by a measuring program (`crates/abstractengine-tools/examples/writer.rs`); the loop
  does not call it. The plan's earlier form of the mind was "thinking as a tool" over LFM3-1.7B
  (`untracked/ARCHITECTURE-2.md:311-326`); the THINKING row of its state table is "this row is AWAITING_TOOL" (`:301`).
- **Tools** (`crates/abstractengine-tools/`): a tool call is surfaced as `Piece::ToolCall`, run by a runner with
  cancel, its result written as a tool turn. A mind could be reached the same way (1360 weighs this).
- **AbstractCore's side** (read only, `b0ea074f`): providers behind `create_llm` (`abstractcore/core/factory.py:10`);
  decision models behind one `DecisionRequest`/`DecisionResponse` whatever the engine
  (`abstractcore/decision/README.md`). Both are role-like abstractions the engine could meet rather than copy (1362).

## What each role's contract must promise (proposed)

| Role | In | Out | Must promise |
|---|---|---|---|
| FRONT | sound, words, notes, tool results | text, speech frames, tool calls, a route request | the `Backend` promises above; stop before the next piece; say what was heard; speak given words (1363) |
| JUDGE | the conversation as words, a question, fixed answers | a choice with probabilities and its time | fixed answers only (never free text read by the loop); a time per question reported; fails loudly if not loaded |
| MIND | the conversation as words (as heard), the question, what was added since | text, streamed, with thinking marked apart | first text and each piece as made; cancel between tokens; a new instruction mid-way (1364); its name and time in the record |

Each role is chosen by configuration (a file or a flag, never an environment variable): which model, which engine,
local or remote. "One model holds several roles" is the default case, not an exception: the front model answering
its own judge questions is today's build.

## Scope

### In scope

- The three role interfaces in plain words, and where each sits in the loop.
- The record: every call says which role answered and which model held it.

### Out of scope

- Choosing models (1369). The routing decision (1360). The engine-to-framework seam (1362).
- Images, music and video as outputs: the contract that admits them is 1366.

## Acceptance criteria

- [ ] A document in the engine states the three roles, their inputs, outputs and promises, and names no model family.
- [ ] A configuration with one model holding all three roles behaves exactly as today's build (same scenarios, same
      decisions), shown by the existing scripted suite.
- [ ] A configuration with a different model per role runs one acceptance conversation end to end, and its record
      names, for every call, the role and the model.
- [ ] Removing the model of a configured role makes the engine refuse to start with a message naming the role (no
      silent fallback to another role's model).

## Receipts

- `abstractengine/crates/abstractengine-core/src/backend.rs`, `judge.rs`, `conversation/mod.rs`, `conversation/listen.rs`.
- `abstractengine/crates/abstractengine-llama/src/judge.rs`, `text.rs`, `lib.rs`.
- `abstractengine/untracked/ARCHITECTURE-2.md`, sections 3.2 and 3.3 a.
- Root item [1353](../universal-engine/1353_engine_contract_between_abstractcore_and_a_speaking_model_engine.md).
