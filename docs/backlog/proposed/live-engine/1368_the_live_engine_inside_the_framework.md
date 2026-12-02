# 1368 — The live engine inside the framework: where a live conversation would be used, and what each place needs

> Package: abstractframework (a map across abstractassistant, abstractgateway, abstractvoice, abstractcore)
> Type: task
> Created: 2026-12-02
> Priority: low
> Labels: live-engine, integration, assistant, gateway, abstractvoice, map, not-started

## Summary

PROPOSED, a map and not a plan. Today every voice path in the framework is turn by turn: record one utterance, wait
for silence, transcribe through the gateway, send the words as text, speak the reply, stop. The live engine
(`abstractengine/`, local, unpublished) listens while it speaks, stops when interrupted and continues from what was
heard. This item maps where such a conversation would be used (the Assistant on the desktop, on the phone and on the
watch; the gateway that serves them), what each place would need from the engine, in which order it would make sense,
and what must not happen on the way: a package per model vendor, or a second voice path that drifts from
AbstractVoice.

## Why

Owner, 2026-12-01: "'live speech' for me would be more listening + speaking at the same time, and with a 'smart
listening' that would use the llm intelligence to understand if it should interrupt to correct or participate, or if
i have indeed finished and i am awaiting for a response? a smarter discussion system that would be realtime
listening and generation." On 2026-12-02: "[…] making sure the engine is built on the proper abstractions, so it
can accomodate other models over time […]".

An engine that only runs in its own terminal app helps nobody else; an engine wired into each app separately becomes
four voice paths. A map before any wiring is the cheap way to avoid the second.

## Current code reality (audited 2026-12-02)

- **The desktop Assistant** (abstractassistant `9bba8ad`): one voice turn per press, "listen once → send → speak the
  reply → stop"; the microphone records one utterance ended by about one second of silence; the gateway transcribes;
  the words are sent like typed text; the reply is spoken
  (`abstractassistant/abstractassistant/core/voice_conversation.py:1-30`; the strip
  `abstractassistant/abstractassistant/ui/voice_strip.py`). An earlier hands-free loop was removed because silence
  was transcribed as "Thank you." and sent (`voice_conversation.py:6-10`). It depends on `abstractvoice[audio-io]`
  (`abstractassistant/abstractassistant/build_macos_app.py:217-247`).
- **The watch** (`abstractassistant/watch/apple/docs/architecture.md`): records 16 kHz mono and "sends after 3 s of
  silence" (`:118`); `POST /runs/{owner}/audio/transcribe` (`:76`, `:143`); the reply read in pieces (`:120`).
- **The phone** (`abstractassistant/phone/iphone`): shares the watch's gateway client package (architecture `:129`).
- **The gateway** (abstractgateway `e17439c7`): speech and transcription model endpoints
  (`src/abstractgateway/routes/gateway.py:19217-19286`). A search of its sources finds no session that streams sound
  both ways (the word "realtime" appears twice: in a list of OpenAI endpoint families,
  `src/abstractgateway/core_endpoint.py:302`, and in a comment of the console page about a memory line,
  `src/abstractgateway/console_ui.py:4320`).
- **AbstractVoice** (`0ad8689`): "voice I/O for AI applications": TTS, STT, microphone, streaming speech output, VAD
  and optional echo cancellation (`abstractvoice/README.md:9-12, :131`).
- **AbstractCore**: OpenAI-compatible audio endpoints in its server (`abstractcore/server/audio_endpoints.py`).
- **The engine**: its own microphone and speaker path, its own echo canceller (a Rust port of SpeexDSP's filter) and
  Apple's voice-processing unit, the latter never run on a device (1358); its planned outward seams, a local server
  with the OpenAI realtime event names and a Python binding, are not built (`abstractengine/docs/DESIGN.md:90-91`).

## The map

| Place | What a live conversation changes | What it needs from the engine | Order (a suggestion) |
|---|---|---|---|
| Desktop Assistant, same Mac as the engine | the orb becomes a conversation that stays open, can be interrupted, and continues | the engine as a local process or library; its record (what was heard, the ledger) shown in the app's transcript | 1: one machine, no network, the measured path |
| Gateway | sessions that carry sound both ways, with the conversation's ledger as the run's history | a seam that carries sound and events (1362, option C), one session per conversation, cancel | 2: what every remote client needs |
| Phone | the same as the desktop, over the network | the gateway's realtime session; the phone's own echo cancellation | 3 |
| Watch | the same, with radio time-outs and battery limits | the gateway's realtime session; a fallback to today's turn path when the link is poor | 4 |

## What must not happen

- A package or a code path per model vendor (owner's ruling, universal-engine track).
- A second voice path that drifts from AbstractVoice: who owns the microphone, the speaker, the echo cancellation and
  the voices must be decided once, and AbstractVoice and the engine must not each grow their own answer in silence.
- A live mode that hides the turn path's failures (the "Thank you." transcribed from silence was found because the
  loop was visible); every decision of the live loop keeps its line in the record.

## Scope

### In scope

- The map above, revised against each repository if the track is promoted.

### Out of scope

- Any change to the Assistant, the gateway, AbstractVoice or AbstractCore: each is its own repository's item.

## Acceptance criteria

- [ ] For each place, the owning repository has an item (or a stated "not now") that cites this map.
- [ ] One decision, recorded as an ADR, says which component owns the microphone, the speaker and the echo
      cancellation when the engine is used inside the framework.
- [ ] The first integration chosen runs one acceptance conversation of the engine (1367) end to end in that app.

## Receipts

- `abstractassistant/abstractassistant/core/voice_conversation.py`, `abstractassistant/abstractassistant/ui/voice_strip.py`,
  `abstractassistant/watch/apple/docs/architecture.md`.
- `abstractgateway/src/abstractgateway/routes/gateway.py`; `abstractvoice/README.md`.
- `abstractengine/docs/DESIGN.md`; item [1358](1358_where_the_live_engine_stands_on_2026_12_02.md).
