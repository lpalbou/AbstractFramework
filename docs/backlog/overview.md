# AbstractFramework Backlog Overview

This root backlog is the framework-level planning ledger for cross-package work. Some older items
use legacy naming and duplicate numeric prefixes; new items should use four-digit global IDs and
the lifecycle folders described by the backlog process.

## Current Counts

2026-12-02: added proposed [1370](proposed/1370_music_backends_registered_by_a_plugin_cannot_be_chosen_per_request_and_a_short_name_falls_back_in_silence.md) (AbstractCore keeps a fixed list of six music backends: a backend that the AbstractMusic plugin registers, listed as installed and usable, cannot be named by a request; and a host given its short name falls back with no error to the highest-priority backend, which can be a remote provider; reported by the AbstractMusic session with its MiniMax-Music3 backend, the two code facts re-read in AbstractCore `f5cf410f`; nothing changed). Proposed 155 → 156 files, counts below.

2026-12-02: added proposed topic track [live engine](proposed/live-engine/README.md), nothing scheduled and nothing built (operator, 2026-12-02: keep the small LFM3 model for fast hearing, speaking, interruption and routing, send hard questions to a stronger model whose answer it speaks, on abstractions that admit other models and outputs; "do not implement it, but create proposed $backlog items on this"; the engine is the local, unpublished `abstractengine/` at `450803d`): [1358](proposed/live-engine/1358_where_the_live_engine_stands_on_2026_12_02.md) (the record: what was built in two days, what holds, and what the small model alone cannot do: a 0.6 s clock for the end of turn, a tripwire for interruptions, sensible replies after an interruption about two times in three at best), [1359](proposed/live-engine/1359_roles_in_a_live_conversation_front_judge_and_mind.md) (FRONT, JUDGE and MIND as roles behind small interfaces, the model per role a setting), [1360](proposed/live-engine/1360_the_front_model_decides_when_a_turn_needs_a_stronger_mind.md) (the front model judges when a turn needs a stronger mind, measured against "never route" and "always route"), [1361](proposed/live-engine/1361_what_the_person_hears_while_the_mind_works.md) (the holding line, the wait sound and their timing, all interruptible), [1362](proposed/live-engine/1362_the_mind_reached_through_abstractcore.md) (any model as the mind through AbstractCore's providers; the Rust-to-Python seam; streaming and cancel), [1363](proposed/live-engine/1363_the_minds_answer_spoken_by_the_front_model.md) (the front model speaks words it did not write: fidelity, sentence-by-sentence start, memory as heard), [1364](proposed/live-engine/1364_interrupting_a_routed_turn.md) (interrupting a routed turn: the state table extended), [1365](proposed/live-engine/1365_turn_taking_judged_by_a_stronger_text_model.md) (turn-taking judged by a stronger text model, under measurement in round 7), [1366](proposed/live-engine/1366_an_engine_contract_for_models_that_do_more_than_speak.md) (declared capabilities and typed pieces of output for models that also make images, music or video), [1367](proposed/live-engine/1367_proof_for_a_routed_conversation.md) (acceptance conversations for routed turns and the measurement lessons as rules), [1368](proposed/live-engine/1368_the_live_engine_inside_the_framework.md) (where a live conversation would be used in the framework: a map) and [1369](proposed/live-engine/1369_live_engine_operator_decision_gate.md) (operator decision gate: the local mind, models kept loaded, the hold, what is said while thinking, licences, conditions to start). Proposed 143 → 155 files, 140 → 152 numbered; the top-level counts in parentheses do not change (items inside a topic folder).

2026-12-01: added proposed topic track [universal engine](proposed/universal-engine/README.md), an idea kept for later and not planned work (operator, 2026-12-01: keep track of a universal engine for models that hear, see, reason and speak, the same on Apple MLX, NVIDIA and AMD, in Rust; for now the LFM3 work goes through mlx-vlm): [1350](proposed/universal-engine/1350_universal_engine_idea_scope_and_history.md) (the idea, its scope options, what each means for AbstractCore, AbstractVoice, AbstractMusic, AbstractVision and mlx-gen, and the history of the first proposal), [1351](proposed/universal-engine/1351_universal_engine_language_and_bindings.md) (Rust, Python, Swift or C++; adopt an existing Rust engine or write one), [1352](proposed/universal-engine/1352_universal_engine_backends_and_portability.md) (one engine per vendor, one portable backend, or an existing portable layer), [1353](proposed/universal-engine/1353_engine_contract_between_abstractcore_and_a_speaking_model_engine.md) (the small interface between AbstractCore and any such engine; also what the mlx-vlm route must meet), [1354](proposed/universal-engine/1354_universal_engine_performance_features_to_design_in.md) (concurrency, speculative decoding, quantized cache, prompt caching, expert streaming, quantization formats: who has each today), [1355](proposed/universal-engine/1355_universal_engine_model_coverage_and_maintenance.md) (what each new architecture would cost), [1356](proposed/universal-engine/1356_universal_engine_open_questions.md) (what we may have forgotten) and [1357](proposed/universal-engine/1357_universal_engine_gate_pilot_and_drop_conditions.md) (operator decision gate: conditions to start, cheapest trials, conditions to drop). Proposed 135 → 143 files. Recount by the same method found the numbered column one short since 1349 (131 (114) recorded, 132 (115) on disk); corrected below to 140 (115) with the eight new items.

2026-11-28: added proposed [1349](proposed/1349_the_installer_signs_abstractcode_in_through_a_gateway_address_left_in_the_shell.md) (the installer's `abstractcode login` step inherits a gateway address exported in the shell, so this computer's admin token can be checked against and saved under another address; found by the review of the AbstractCode sign-in order change). Proposed 134 → 135.

2026-11-25: added proposed [1346](proposed/1346_an_account_marked_read_only_can_still_write_its_own_conversations.md) (a `readonly` / `gateway:read` account renames, archives and starts runs: scopes are read only after the admin gate, and the middleware always asks for an admin), [1347](proposed/1347_two_accounts_whose_names_differ_only_by_case_share_one_data_folder_on_windows.md) (`alice` and `ALICE` share one folder on Windows: no case folding in the folder name or the duplicate check) and [1348](proposed/1348_gateway_files_written_with_tempfile_mkstemp_hang_on_a_folder_that_refuses_new_files.md) (20 gateway modules still write through `tempfile.mkstemp`, which spins on a folder that refuses new files on Windows; move them onto `json_store.py`), all three found by the adversarial review of the session-title route (1343, AbstractGateway #117) and pre-existing; 1343 and 1341 updated with the final gateway facts. Proposed +3, counts below.

2026-11-25: completed [1341](completed/1341_windows_command_sandbox_for_deny_everything_and_read_only_default.md) (Windows sandboxes commands under every workspace setting: AbstractCore 2.39.0 #54 and AbstractRuntime 0.21.0 #51 merged and on PyPI; AbstractGateway 0.24.0 #117 and root 0.14.4 #79 released, and the root CI's fresh Windows install reports state `sandboxed` and runs a command under all three workspace settings; not met: Git Bash under the two stricter settings while another MSYS2 program runs, Windows' own `ssh-keygen`, the gateway job's skip gate) and [1343](completed/1343_rename_a_conversation_with_a_stored_session_title.md) (rename a conversation: ui-kit 0.9.30 #69 merged and on npm, AbstractGateway 0.24.0 #117, Code web 0.16.4 #50 and root 0.14.4 #79 merged and published; an unreadable names file is reported on `/runs` instead of answering 500, by design), both shipped by root release 0.14.4 (PR #79, tag v0.14.4); the operator's machine still runs gateway 0.23.0; added proposed [1344](proposed/1344_terminal_client_assistant_and_observer_show_and_set_the_stored_conversation_name.md) (the terminal client, the Assistant and the Observer do not read the stored name) and [1345](proposed/1345_windows_openssh_ssh_keygen_fails_on_the_public_key_inside_the_command_sandbox.md) (Windows' OpenSSH `ssh-keygen` fails on the public key inside the sandbox, cause not identified). Planned -2, proposed +2, completed +2, counts below.

2026-11-24: completed [1339](completed/1339_framework_release_that_delivers_the_windows_command_sandbox.md) and [1340](completed/1340_windows_installer_upgrades_a_gateway_started_at_login.md): AbstractFramework 0.14.3 (root PR #77, tag v0.14.3, PyPI) pins gateway 0.23.0 / core 2.38.0 / runtime 0.20.0 / code web 0.16.3, so the one-line installer delivers the Windows command sandbox, and install.ps1 upgrades a gateway started at login; root CI now runs an agent command inside the sandbox on the fresh Windows install (PR #78). Planned -2, completed +2, counts below.

2026-11-24: added planned [1343](planned/1343_rename_a_conversation_with_a_stored_session_title.md) (rename a conversation: the gateway stores and serves no session title and the sidebar row is the shared ui-kit card, so it needs a gateway route and `/runs` field, a ui-kit rename slot, then the AbstractCode web wiring; gateway 0937 model-written titles depends on it). Planned +1, counts below.

2026-11-24: added planned [1339](planned/1339_framework_release_that_delivers_the_windows_command_sandbox.md) (the one-line installer still installs gateway 0.22.0: a framework release pinning gateway 0.23.0 / core 2.38.0 / runtime 0.20.0 delivers the Windows command sandbox; operator GO), [1340](planned/1340_windows_installer_upgrades_a_gateway_started_at_login.md) (install.ps1 does not recognise a gateway started at login and refuses to upgrade; fix on local branch `windows-command-sandbox`, commit 1195485) and [1341](planned/1341_windows_command_sandbox_for_deny_everything_and_read_only_default.md) (Windows still refuses commands under "Deny everything, allow listed workspaces" and under a read-only default; prototypes in `evidence/1341_windows_sandbox_remaining_postures/`); added proposed [1342](proposed/1342_windows_command_path_follow_ups_from_the_sandbox_work.md) (seven Windows defects found next to the sandbox work, to triage). Planned +3, proposed +1, counts below.

2026-11-22: added planned [1338](planned/1338_windows_own_time_loop_process_identity_and_locks.md) (own time could never run on Windows; architect pass recorded in the item; planned +1, counts below).

2026-11-22: added planned [1337](planned/1337_default_voice_supertonic_m2_for_every_ai_and_entity.md) (operator directive: M2 default voice; entities are born voiceless today). Recount by the same method found planned drift: 223 files on disk vs 219 recorded (nested, unnumbered; corrected below to 224 with 1337), and duplicate four-digit prefixes 1199 and 1205, contrary to the uniqueness note below; not renamed in this pass.

2026-11-14: added proposed [1336](proposed/1336_console_long_model_names_on_mobile.md) after released-Console browser QA; its card children clip at 400 px even with no document overflow. Counts below were recomputed using the same file/prefix method; no existing item changed state.

Recounted on 2026-11-10 after the backlog hygiene pass (completed 1145, 1146, 1162, 1178, 1180; planned 1188–1191;
1168 stays planned with a ledger), same method, run by script over every state folder; every four-digit prefix still
unique. Earlier recount: 2026-11-08 ~15:00 after the understanding-pass track (planned 1171, 1174, 1179; proposed 1172, 1173,
1175–1178; completed 1180) with the method below, run by script over every state folder. The previous figures
(planned 197/153, proposed 108/105, completed 307/124) had left out the `accumulated-evidence/` topic folders
(4 planned, 3 proposed, 3 completed items, 1088–1095) — a `*evidence*` glob instead of the stated `*/evidence/*`;
corrected here, so the jump is +4/+3/+3 of drift plus this pass's +3/+6/+1. **Numbering note (2026-11-08):** ids are
global across the framework repos this week: 1166 is AbstractGateway's session-kinds item
(`abstractgateway/docs/backlog/planned/1166_…`), 1167 and 1168 are root items, 1169 and 1170 were reserved and filed
by the framework seat (1169 proposed, 1170 planned); this pass starts at 1171 and uses 1171–1180. Earlier recount: 2026-11-08 after merging release/0.13.1 into main (items 1137–1152, ADR 0053 and 0054) and the proposed 1133–1136 topic track (nested items). Historical changes: on 2026-11-03 after the backlog repair (renumbered duplicates 1108–1112, 0.12.0 record 1113,
1098 split into 1098 + 1114) the model idle-unload item 1115 (0895 deprecated, superseded), the decision gate 1117 (2026-11-04) the hygiene pass that closed 0874, 0872, 1104, 1105 and 1107, then 0955/0969 (Core #49) and proposed 1118, and the digital identity items 1119 (planned) / 1120 (proposed) with ADR 0052 (2026-11-04), and on 2026-11-07 the closing of 1115 and 1103 (moved to completed). Method, per state folder: `find <state> -name '*.md' ! -name README.md
! -name 'template*' ! -path '*/evidence/*'` (topic subfolders included, evidence folders excluded) for
**Files**; the same with a four-digit `NNNN_` prefix for **Numbered**. Counts are files, not unique
IDs: the legacy three-digit and hub-era names (the difference between the two columns) are tracked by
[0889](planned/0889_normalize_the_legacy_root_backlog.md). Every four-digit `NNNN_` prefix is now unique
across all folders (checked with `uniq -d` over the prefixes).

| State | Files (top level) | Numbered `NNNN_` (top level) | Notes |
|---|---|---|---|
| Planned | 225 (168) | 177 (124) | 1343 rename a conversation: a stored session title on the gateway, editable from the sidebar (2026-11-24). 1341 Windows command sandbox for "Deny everything, allow listed workspaces" and a read-only default (2026-11-24). 1340 Windows installer upgrades a gateway started at login (2026-11-24). 1339 framework release that delivers the Windows command sandbox through the one-line installer (2026-11-24). 1338 Windows: own time starts, is seen running and stops (process identity through one module, real-interpreter spawn, cross-process locks; operator report 2026-11-22). 1337 default voice Supertonic M2 for every AI and entity, OpenAI voice when no local voice engine (operator 2026-11-22; two decisions open). 1209 release recovery: complete pending code, audit branches/worktrees and consumer seams, strengthen release skills, clean main/build candidate (2026-11-13). 1208 core llama CUDA swap: sticky failed marker, uv off PATH (2026-11-11). 1207 site screenshots from the released matrix (2026-11-11). 1204 ledger rows show tools/files per step (2026-11-10). 1201 topic versions churn at every rest (2026-11-10). 1198 communities follow-ups (2026-11-10). 1195 load performance (Code web restore, Entity Settings), 1196 actionable live activity panel, 1197 self-knowledge brief in the prefix (in progress) (2026-11-10). 1194 night authoring budget as a Mind setting (2026-11-10). 1193 Stop fence: four gateway residuals after the fourth review (2026-11-10). 1192 local gate: `python -m pip` inside a job venv resolves to uv; 'cargo publish' text skips steps (2026-11-10). 2026-11-10 (hygiene): 1180, 1145, 1146 and 1162 moved to completed (−4); new next-wave items 1188 the entity probes its own runtime and personal ticks are real runs (1145 steps 3–4), 1189 inline `@mentions` in the composer text with per-entity segments, 1190 the memory graph's whole-life access-count scale served by the gateway, 1191 shipped agent bundles bake 20 iterations and START_SUBWORKFLOW drops the ceiling (+4); 1179 release wave refreshed (in preparation, no longer paused). 1187 a mention becomes a job by the entity's own judgment, report-back, job button (operator agreed 2026-11-09; after 0.14.0). PAUSED 2026-11-08 (operator: pause all dev; resume item by item on explicit go): 1171 understanding drain in turns and idle windows (track `planned/understanding-pass/`, state at pause recorded; reconcile with the tracked `drain_authoring` first), 1170 session kinds client halves, FIRST next release (operator 2026-11-08); 1168 an unreachable model endpoint parks the step; the run continues when it is back (operator ruling 2026-11-08; the park is built in Core and Runtime, the decision wait is the next release: ledger 2026-11-10); 1167 a remote model call never waits behind local GPU work; a stored MTP default degrades to off (2026-11-08); 1164 an instant generation failure reported as a two-hour timeout, breaker opens (core, 2026-11-08); 1158 gateway scalability and concurrency (HIGH, operator 2026-11-08); 1137 follow-ups after the 0.13.1 wave (2026-11-07). 1119 digital identity: avatar, voice, fingerprint, track record and reputation per entity, by reference (ADR 0052, 2026-11-04). 1117 operator decision gate: does a gateway stop need `EffectInterrupted`, or does the runtime simply stop (2026-11-04). Includes residual conversation accessibility/KV/device validation 1088/1089/1094/1095; composable activity 1083 remains planned. |
| Proposed | 156 (119) | 153 (116) | 1370 a music backend registered by a plugin cannot be chosen per request, and a short name falls back in silence to another backend (AbstractCore; found with AbstractMusic's MiniMax-Music3 backend, 2026-12-02). 1358 to 1369 live engine: a small model that hears, speaks and routes hard questions to a stronger one, on abstractions that admit other models; proposed, nothing built; 1369 is its operator decision gate (track `proposed/live-engine/`, 2026-12-02). 1350–1357 universal engine for models that hear, see, reason and speak, the same on Apple, NVIDIA and AMD: an idea kept for later, not started; 1357 is its operator decision gate (track `proposed/universal-engine/`, 2026-12-01). 1349 the installer signs AbstractCode in through a gateway address left in the shell (2026-11-28). 1348 gateway files written with tempfile.mkstemp hang on a folder that refuses new files (2026-11-25). 1347 two accounts whose names differ only by case share one data folder on Windows (2026-11-25). 1346 an account marked read-only can still write its own conversations (2026-11-25). 1345 Windows: OpenSSH's ssh-keygen fails on the public key inside the command sandbox (2026-11-25). 1344 the terminal client, the Assistant and the Observer show and set a conversation's stored name (2026-11-25). 1342 Windows defects found next to the command sandbox, to triage (2026-11-24). 1211 Avatar0.2 → TUI/console family migration: breaking public enum, operator scope pending (2026-11-13). 1205 owner closes a memory from the app (2026-11-10). 1202 watchdog kill under machine starvation (2026-11-10). 1200 a Flow powers the entity's cognition (2026-11-10). 1199 rename the reserved @agent chip (2026-11-10). 2026-11-10: 1178 moved to completed (built as runtime `3cafac9`; −1); 1175 gains the guardian's life-cycle rights. 2026-11-09: 1186 private means private from others, not from the owner (ping the operator before any build); 1185 every interaction forms a memory; sleep may fold or prune the empty ones (decision gate on the second half). 2026-11-08 (paused): 1172 ripple + `revise` election + wake cue and 1173 extraction consumer (track `proposed/understanding-pass/`), 1175 "may visit" permission, 1176 an entity as a conversation's responder, 1177 seat missions still say AUDIT ONLY (decision gate); 1169 endpoint park gateway prober + kit wording (not this release, operator 2026-11-08); 1165 sandboxed agent code uses the gateway's models without the user's keys (design first, 2026-11-08); 1160 `search_files` virtualenv defaults and a walk-cost footer in core, no deadline (operator 2026-11-08: no arbitrary interrupts; from the eight-minute search incident); 1133–1136 tool execution placement (topic track `proposed/tool-execution-placement/`, Codex 2026-11-07); 1150 sleep/dream phases on request or accumulation (not a priority); 1151 one UI component contract across TUI, kit and a shared Swift package; 1152 inference resource orchestration (discussion before build; not this release); 1143 admin never sees a token (R4, deprioritized); 1144 spoken language lean path (deprioritized); 1141 authorized tools never ask again (Codex finding 2026-11-05); 1142 Notes processing status tells the truth; 1140 one gateway connection per browser origin, shared by every tab (design recorded 2026-11-07); 1138 talk to entities from Code, the Assistant and Notes (`@castor`, operator direction 2026-11-07); 1139 make Code vs Assistant clear (2026-11-07). 1130 Context7 serves each package's current docs after every release (refresh API after publish, 2026-11-05); 1129 the avatar style the Watch cannot draw (`iphone-weave`): a Watch code or a phone-only mark (2026-11-05); 1128 gateway tests that fail by timing or coincidence, and two checks that check nothing (0.20.0 release gate, #106 review, 2026-11-05); 1127 local gate: `--release-tag` skips ci jobs green on the same head; one gate per machine (2026-11-05); 1126 install manifest field reference moves to api.md (llms scope follow-up, 2026-11-04); 1124 read-aloud replay cache per segment, 120 min (later release, 2026-11-04); 1125 Assistant theme refresh command runs and copies the kit palette (2026-11-04); 1123 Watch UI tests: one depends on the clock, four fail on 42 mm (2026-11-04); 1122 Observer board end-user copy in plain words (seven findings from the #19 review, 2026-11-04); 1121 kit voice picker: "Create a voice" folds below the picker, plain labels (Entity #17 review, 2026-11-04); 1120 how the digital identity is fed and evolves: external feedback from users and agents first (operator ruling 2026-11-04); 1118 Core console TUI engine-filter test waits on the request, not on the screen (flaky, 2026-11-03); 1114 one conversation projection (split from 1098, 2026-11-03), 1110–1112 entity handles / @mention / federation (renumbered from 0212–0214), 1101 keep-awake on Linux/Windows (2026-11-02), 1098 typed voice block (deferred 2026-11-02), 1090 knowledge, 1091 broad audit and 1097 (2026-11-03: one live line + Findings panel on branches, typed `progress | finding` updates; merge and app re-sync remain) remain proposed in the conversation track; includes Avatar release prerequisites 1079. |
| Completed | 321 (297) | 138 (114) | 1341 Windows command sandbox under every workspace setting, and 1343 rename a conversation with a stored session title (2026-11-25; released in AbstractFramework 0.14.4 with AbstractGateway 0.24.0). 1339 framework release 0.14.3 delivers the Windows command sandbox through the one-line installer, and 1340 the Windows installer upgrades a gateway started at login (2026-11-24). 2026-11-10 (hygiene, built on main, unreleased, ship with 1179): 1180 an activated skill is always reachable; 1145 tool results kept whole in the entity's home (steps 1–2; 3–4 → 1188); 1146 every memory's title and summary authored with it (rest of the track stays in 1171–1173, private entries in 1186); 1162 MCP `{}` handshake (core); 1178 personal off ends own time awake (moved from proposed). 1184 a visit never fails on a busy entity (built 2026-11-09, local commits; OPERATOR REVIEW PENDING; operator tested the live stack 2026-11-09 evening). 1181 one-time understanding backfill, 2,176 texts in four homes on theforge (drafted as "1137", 2026-11-08). 1115 model idle unload (Core 2.34.0 / Runtime 0.18.0 / Gateway 0.20.0) and 1103 a stop never fails a run (Runtime 0.17.0 / Gateway 0.20.0), closed 2026-11-07. 1132 release record of root 0.13.0 (2026-11-06). 0955 and 0969 (abstractcore 2.34.0, PR #49). 0874, 0872, 1104, 1105, 1107 closed as done after a check against the code (2026-11-03 hygiene). 1113 release record of root 0.12.0; 1108 and 1109 renumbered from 1028 and 1072. Includes the shared composer default 1096, conversational control/questions 1092/1093, shared reads 1087 and avatar/rendering/context 1078/1081/1082. |
| Deprecated | 4 (4) | 4 (4) | 1199 @agent rename rejected (2026-11-11). 0895 MLX idle/TTL unload (superseded by 1115, 2026-11-03); 0858 and the earlier record. |
| Recurrent | 3 (3) | 1 (1) | Backlog/ADR hygiene, follow-up triage and 1060 security/resilience/latency duty. |

Not counted: `fable-opinions/agency_deep_dive_and_codex_comparison.md` (analysis, unindexed; 0889).

## Client-device and Gateway-host Tool Execution (proposed)

[Track audit and reading order](proposed/tool-execution-placement/README.md), created 2026-11-07:

| Item | Proposed scope | Promotion condition |
|---|---|---|
| [1133](proposed/tool-execution-placement/1133_explicit_tool_execution_targets_and_per_call_routing.md) | Explicit admitted bindings before resource rewriting; one optional read-only client adapter | Agree adapter owner, authority and compatibility contract |
| [1134](proposed/tool-execution-placement/1134_durable_client_tool_jobs_and_uncertain_outcome_recovery.md) | Validated client completions, durable applied receipts and reconnect | 1133 plus commit/recovery contract and bounded delivery |
| [1135](proposed/tool-execution-placement/1135_server_owned_runtime_and_artifact_tool_capabilities.md) | Existing scoped read-only ledger/artifact capabilities | Independent initial inventory; mixed execution later; align with 1059 |
| [1136](proposed/tool-execution-placement/1136_execution_provenance_and_agent_topology_grounding.md) | Minimal attributed provenance and resource/data-destination clarity | Current-topology truth independent; binding/recovery views later |

All four are P2 proposals. Gateway currently runs on the operator's laptop; theforge-nvidia is
inference-only. Moving Gateway would move default host tools. The proposals explicitly distinguish
Gateway host from client device even when colocated. Durable JOB waits exist, but reconnect delivery
and safe recovery of uncertain client side effects need a complete contract. No implementation or
agora coordination in this pass, per operator instruction.

**2026-11-07 refinement:** one architect and one adversarial reviewer independently inspected
Core/Runtime/Gateway and compared three alternatives. [Review and dispositions](evidence/1133/architecture-review.md)
recommend a narrow adapter inside existing Runtime effects/waits, with reservations. Added dated
VS Code, Temporal, LangGraph, MCP Tasks and Claude examples with explicit differences. No second
scheduler/ledger or forced Core binding schema; exact client-completion authority and applied
receipt recovery are promotion gates. All four remain proposed; counts unchanged.

## Understanding Pass Track (planned/proposed, paused)

[Track README and reading order](planned/understanding-pass/README.md) (proposed half:
[README](proposed/understanding-pass/README.md)), created 2026-11-08; parent
[1146](completed/1146_understanding_pass_summaries_always_computed.md) (completed 2026-11-10 for the authored title-and-summary part). Paused by operator ruling 2026-11-08.

| Item | State | Scope |
|---|---|---|
| [1171](planned/understanding-pass/1171_understanding_drain_in_turns_and_idle_windows.md) | planned, paused | Runtime drain + gateway drain parts; contract and the eleven corrections as acceptance; runtime half untracked, gateway `5df15719` kept, visit drain reverted |
| [1172](proposed/understanding-pass/1172_ripple_revise_election_and_wake_cue.md) | proposed | `revise` election, ripple kinds drained, wake cue (runtime draft 0870 over memory 0061) |
| [1173](proposed/understanding-pass/1173_extraction_capability_gets_its_consumer.md) | proposed | The `extraction` capability's consumer (memory 0050/0051) |
| [1179](planned/1179_release_wave_understanding_pass.md) | planned, in preparation (refresh 2026-11-10) | Core first and alone → tier 0 → memory after the Stop fence → runtime → agent → gateway → apps after the gateway is visible → root; unpublished inventory; gates |
| [1181](completed/1181_one_time_understanding_backfill_on_theforge.md) | completed 2026-11-08 | 2,176 texts rewritten/narrated in nerin, castor, hypnos, ephemeral; 4 concurrent best; backups kept |

Sleep/dream redesign [1150](proposed/1150_sleep_and_dream_phases_on_request_or_accumulation.md) and the generation
gate as a design item [1152](proposed/1152_inference_resource_orchestration.md) carry 2026-11-08 notes linking the
design. Entity mentions: slice 1 [1174](planned/1174_at_entity_in_the_desktop_assistant_via_summon_into_session.md)
(planned, paused), umbrella [1138](proposed/1138_talk_to_entities_from_code_assistant_and_notes.md) with the slice
table, [0998](proposed/0998_at_mentions_of_agents_and_entities_in_a_session.md) /
[1110](proposed/1110_entity_handles_and_summoning_addresses.md) /
[1111](proposed/1111_at_mention_summoning_in_conversation.md) /
[1112](proposed/1112_cross_gateway_entity_federation_handshake_keychain.md) updated.

## Next Recommended Work

**2026-11-10 — the release wave is in preparation (development resumed 2026-11-09 13:10).** Read the refresh of
[1179](planned/1179_release_wave_understanding_pass.md): Core 2.35.0 first and alone (candidate `8b970550`), tier 0 in
parallel (voice candidate `2b98d1e`, skill, UIC ui-kit 0.9.27 / panel-chat 0.9.11, TUI, avatar, Flow), memory only
after the Stop fence (runtime half built, gateway half pending: no gateway restart until it lands), then runtime →
agent → gateway → apps → candidate → root 0.14.0 on the operator's GO. Next wave, after 0.14.0:
[1170](planned/1170_session_kinds_client_halves.md) (first), [1187](planned/1187_a_mention_becomes_a_job_by_the_entitys_own_judgment.md),
[1189](planned/1189_inline_mentions_in_the_composer_text_with_badges_and_per_entity_segments.md),
[1188](planned/1188_the_entity_probes_its_own_runtime_and_personal_ticks_are_real_runtime_runs.md),
[1190](planned/1190_the_memory_graph_shows_whole_life_access_counts_served_by_the_gateway.md),
[1191](planned/1191_shipped_agent_bundles_bake_20_iterations_and_subworkflows_drop_the_ceiling.md) and the decision wait of
[1168](planned/1168_an_unreachable_model_endpoint_parks_the_step_and_the_run_continues_when_it_is_back.md).

**2026-11-08 ~15:00 — ALL DEV IS PAUSED by operator ruling ("pause all dev and create backlog items for them").**
Work resumes item by item, only on the operator's explicit go for that item; nothing is published meanwhile. The
paused work is recorded as 1171 (understanding drain; state at pause), 1174 (`@entity` in the desktop Assistant),
1179 (release wave), with proposed follow-ups 1172, 1173, 1175–1178; the backfill 1180 is done. All commits named in
those items are local on each repo's `main`.

**2026-11-05 workspace freshness prevention completed locally:** [1131](completed/1131_pull_before_edits_branches_and_prs.md) requires proactive pulls before edits, branch/worktree creation and PR submission, plus after merges (ADR 0051). Automatic build/start gates were removed after the operator clarification. Root/site publication remains held.

**2026-11-01 optional avatar conversation — implemented and locally validated:**
[1092 live participation](completed/accumulated-evidence/1092_reply_to_breves_during_active_work.md)
and [1093 durable questions](completed/accumulated-evidence/1093_question_state_and_durable_clarification_deadlines.md)
are completed. Code/Assistant web, Entity driver/Flow and Watch have a second public view;
ordinary chat and technical views remain the default. The [delivery receipt](evidence/1088/delivery.md)
records real local-model correction, browser/native tests and limitations.
[1088/1089/1094/1095](planned/accumulated-evidence/README.md) retain manual accessibility,
quantitative KV and physical Watch/human validation. The [roadmap](proposed/accumulated-evidence/README.md)
distinguishes source delivery from these checks. ADRs [0045](../adr/0045-conversational-questions-and-clarification-deadlines.md)
and [0046](../adr/0046-optional-public-conversation-view.md) are accepted; 0044 remains proposed.
[1090 optional structured knowledge](proposed/accumulated-evidence/1090_session_evidence_collections_and_optional_knowledge_projection.md)
and [1091 broad warning/retrieval audit](proposed/accumulated-evidence/1091_tool_observation_preview_warning_and_retrieval_audit.md)
remain separately gated. The [Koine PDF intake](../../abstractsemantics/docs/backlog/proposed/0004_review_koine_general_vocabulary_and_modeling_contract.md)
is preserved; review/adoption is unstarted. No package publication or production restart.

[1087 cross-device session read receipts](completed/1087_cross_device_session_read_receipts.md)
is completed: Gateway-owned immutable reads synchronize Code/Assistant web and updated Apple
clients without resolving human attention. Native apps require rebuild/install.

**2026-10-31 avatar rendering and contextual interaction completed locally:**
[1081 rendering](completed/1081_avatar_rendering_fidelity_and_platform_quality.md) improves
Watch Halo/Wave/Hover/Rings/Eye with shared material compositing, bounded browser quality and
cached terminal rasters. [Rendering evidence/try guide](evidence/1081/README.md).
[1082 contextual selection](completed/1082_contextual_content_selection_and_agent_steering.md)
delivers click gaze, mapped highlights and explicit Explain/Context/Change draft actions through
the normal Send/steer path. [Interaction guide/evidence](evidence/1082/README.md).
Independent review approved; local builds/tests and coredoc pass. No package publication or
production/Gateway restart; Watch/iPhone remain unchanged read-only references.

Next: review the future [1083 composable activity](planned/1083_composable_entity_activity_and_avatar_state_contract.md)
and [1084 expression/personality](proposed/1084_entity_expression_and_personality_grounded_visual_behavior.md)
contracts under [proposed ADR 0044](../adr/0044-composable-activity-and-expression-presentation.md),
preserving canonical visit/work/personal/sleep and separate sleep stages/activity/expression/persona.
[1085](proposed/1085_widget_owned_terminal_images_with_clipping_and_occlusion.md) tracks image
placement ownership needed before terminal avatar widgets can safely adopt floating pixel protocols.
[1086](proposed/1086_logical_source_geometry_for_custom_transcript_blocks.md) preserves the
producer-authored geometry needed for semantic hits on custom user/tool/JSON draw blocks.
Registry distribution/floors remain [1079](proposed/1079_abstractavatar_registry_release_and_consumer_distribution.md)
for the next explicitly authorized release wave.

**2026-10-31 streamed voice output repair verified:**
[1080](completed/1080_streamed_voice_output_drain_and_recovery.md) corrects pause/cancellation and
stale-completion handling, adds output-only recovery and responsive Stop, and records 299 passing
tests plus a real macOS output recovery check. Sources remain local; the running tray still needs
an Assistant-only restart. Publish matching Voice/player support before an eventual Assistant
release and propagate floors in that authorized wave. The original hardware/pause trigger is unknown.

**2026-10-31 AbstractAvatar implementation completed:**
[1078](completed/1078_abstractavatar_shared_procedural_generation_and_platform_players.md) delivered
the 44-design shared procedural generator, generic/opt-in TUI player, UIC and web/desktop Assistant
adoption, coredoc and adversarial approval. Source is on GitHub; seven core CI jobs are green on
Linux/macOS/Windows and Wasm. All 569 watched Apple files are unchanged. Packages remain unpublished;
[1079](proposed/1079_abstractavatar_registry_release_and_consumer_distribution.md) preserves release
prerequisites for the next authorized wave. [Evidence](evidence/1078/README.md).

**2026-10-31 machine-resource orchestration reaffirmed as important:**
[0991](planned/0991_model_residency_and_gpu_memory_management.md) is the existing cross-engine
umbrella. Its current-code update links Core 0870/0872, Runtime 0866, Gateway 0978 and the
[1064 concurrency proof](planned/1064_concurrency_correctness_and_benchmark.md). Shared GGUF
weights/slots and Gateway pool borrowing already exist; queue controls/replay, text/embedding
reservation order and the integrated multi-user/session plus real-hardware proof remain open.
Core owns allocation/scheduling under its ADRs 0010/0011; avoid a competing host scheduler or a
duplicate umbrella. The older September implementation notes are historical, not the current
release matrix.

**2026-10-30 selected-session subscriptions investigated, implementation proposed:**
[1077](proposed/1077_reactive_session_subscriptions_for_thin_clients.md) confirms Code's
five-vs-four turn mismatch and defines reusable session observation over existing
account SSE and canonical run views. Includes start publication timing, concurrent
root/approval preservation, cursor recovery and clean unsubscribe. Four worker
investigations; no subscription code or live user state changed. [1058](proposed/1058_unified_typed_push_system_across_os.md)
is background notification delivery, a separate concern.

**2026-10-25 events and attention track COMPLETED** ([README](completed/events-and-attention/README.md), items 1038–1048 built, tested and deployed locally, nothing published; proposed 1049 push relay and [1050](proposed/1050_events_and_attention_follow_ups.md) follow-ups incl. the release prerequisites): run origin, CloudEvents trigger envelope, per-user trigger connections and the console Triggers page,
signed webhook ingress, RSS/Atom feed source, N mailboxes per user, the `SCHEDULE_RUN` effect, the per-user event
stream (with the mailbox fan-out cap fix as prerequisite), app consumers and the Flow trigger interface, three E2E
examples and the coredoc pass. Design record with two adversarial rounds: `untracked/design/attention-triggers-replay-2026-10-25.md`.

**2026-10-18 media repair remains open:** [1027](planned/1027_restore_media_endpoint_resolution_and_verify_remote_iphone_images.md)
records Runtime `80a1887`, the related orchestrator/iPhone commits and durable test/ledger
[evidence](evidence/1027/README.md). Published-version reproduction is red before / green
after the Runtime fix; real remote voice passes. Remote Runtime deployment/restart, the
selected dependency combination and live t2i/i2i plus phone reload verification remain
required. No remote deployment or package publication occurred in this task.

**Release state (2026-09-26): the 2026-09-25/26 mission wave is RELEASED** (root `abstractframework`
0.4.0; record [0921](completed/0921_release_wave_2026_09_26.md), ledger
`untracked/release-2026-09-26/STATUS.md`, see [Release Trace](#release-trace)). Its release steps
closed: [0899](completed/0899_npm_relock_and_kit_floors_after_the_kit_publishes.md) (relocks tagged)
and [0857](completed/0857_crates_io_trusted_publishing_for_console_crates.md) (console crate 0.9.0
published by CI through trusted publishing). [0890](completed/0890_wire_bundled_flow_interface_pins_and_rebuild_gateway_bundles.md)
is done (gateway deep-research 0.1.8 shipped; the flow side is on abstractflow `wave2/mount`, unreleased). Local stacks: rerun
`./scripts/start-local.sh --build` to run the released code.

**Automations v1 BUILT, TESTED, AWAITING THE OPERATOR'S VALIDATION (2026-09-27)** (record [0928](completed/0928_automations_v1_runtime_native_scheduled_and_triggered_tasks.md)).
- Six packages hold local, unpushed commits with no version bump: runtime, gateway, abstractuic, flow, observer and assistant.
- Adversarial reviews 41–54 are all GO after their fixes.
- The E2E with the operator's MLX model passed all 9 items: the AAPL growing monitor and the memory monitor ran for real,
  with restart, replay and discuss.
- **Next: the operator tests; then the release wave [0941](completed/0941_automations_v1_release_wave_floors_bumps_and_root_pins.md)** (released 2026-09-27 with root 0.5.0)
  (runtime → gateway with the raised runtime floor → ui-kit/panel-chat → flow → observer → assistant → root pins), each
  step with its own explicit go.
- Follow-ups: [0937](planned/0937_automations_store_level_exact_key_lookups_and_read_performance.md) (read performance),
  [0938](planned/0938_runtime_start_session_starts_on_duck_typed_stores_documented_and_refused.md) (duck-typed stores),
  [0939](planned/0939_json_run_store_recency_order_follows_updated_at_not_mtime.md) (JSON order after a restore),
  [0940](planned/0940_observer_automate_form_refuses_server_owned_input_keys.md) (Observer Advanced keys).
- Then 0929 (v2 external triggers) and 0930 (Code and console surfaces).

**2026-09-27 10:07 CEST wave RELEASED** (record [0936](completed/0936_release_wave_2026_09_27.md)): agent 0.3.16, assistant 0.7.0, root 0.4.2.
**Patch wave RELEASED 2026-09-27 00:55 CEST** (record [0932](completed/0932_release_patch_wave_2026_09_26.md)): runtime 0.5.1, core 2.16.1,
agent 0.3.15, gateway 0.5.1, assistant 0.6.1, root 0.4.1; closed 0918, 0922, 0923; new 0933 (gateway file-tail flake = real bug); decision gate 0925 still open.
**Next wave: Automations v1 (0928)**. It is built and tested but unreleased; see the first paragraph above and 0941.

Release follow-ups after the 2026-09-26 wave:

1. Owner actions: sign and notarize the Mac installer
   ([0868](planned/0868_sign_and_notarize_the_mac_installer.md); the v0.4.0 `.pkg` is unsigned);
   refresh the stale "AUDIT ONLY" seat texts ([0904](proposed/0904_refresh_the_audit_only_seat_missions.md));
   decide whether observer gets GitHub releases (its `release.yml` has no release job).
2. Wave 2 (2026-09-28, untracked/wave2/PLAN.md; root 0.6.0 staged on `wave2/root`): recorded completed
   0890, 0930 (AbstractCode half; the console half is 0971), 0943, 0946–0950, and 0941 (released with
   root 0.5.0 on 2026-09-27). Released so far: voice 0.13.0, core 2.18.0 (+ console crate 0.4.0), runtime
   0.7.1, agent 0.3.17, AbstractUIC v0.1.14, abstractcode 0.7.0 / web 0.6.0; pending: gateway 0.7.0,
   ui-kit 0.1.15, flow 0.4.0, continuum 0.4.0, entity 0.3.0, observer 0.2.0, assistant 0.9.0, root 0.6.0.
   Follow-ups filed 0951–0976 (below); operator actions: [0952](completed/0952_monitor_memory_npm_trusted_publisher.md) (done 2026-09-28)
   (npm trusted publisher for monitor-memory) and the decision gate
   [0961](planned/0961_agent_200k_tool_result_clamp_decision.md) (agent 200k tool-result clamp).
3. Wave follow-ups: [0918](completed/0918_agent_must_not_publish_reasoning_with_tool_markup_as_the_answer.md)
   (tool calls in a thinking block; core half in 2.16.0),
   [0919](proposed/0919_core_analyze_code_crashes_python39_on_unclosed_triple_quote.md) (`analyze_code`
   on Python 3.9), [0920](proposed/0920_gateway_identity_card_flaky_minute_match.md) (identity-card
   minute flake).
4. The XP experiment outcome may lead to an abstractcore 2.16.1 patch (no evidence on disk yet; any
   patch needs its own explicit operator go).

Earlier release follow-ups (after the 2026-09-24 waves; still open unless noted):

1. Owner actions and decision gates: sign and notarize the Mac installer
   ([0868](planned/0868_sign_and_notarize_the_mac_installer.md)); the Apple text tiers
   ([0869](completed/0869_apple_text_tier_boundaries_vs_the_fit_budget.md), closed: tiers unchanged by operator ruling, fit estimate in abstractcore 2.19.0); rule on the
   gateway roles ([0870](planned/0870_operator_rulings_for_gateway_roles_0862.md)); crates.io
   trusted publishing ([0857](completed/0857_crates_io_trusted_publishing_for_console_crates.md), done 2026-09-26).
2. Public-surface leaks first: the gateway docs site publishes `docs/backlog/**`
   ([0884](planned/docs-hygiene/0884_gateway_docs_site_excludes_the_backlog.md)); the console ships
   maintainer HTML comments ([0885](planned/docs-hygiene/0885_gateway_console_ships_no_internal_html_comments.md)).
3. Next abstractcore patch: default MLX id ([0874](completed/0874_core_default_mlx_model_id_names_a_missing_repo.md), done: shipped in 2.15.2) and
   llms sources ([0882](planned/docs-hygiene/0882_core_llms_sources_cover_every_user_page.md)) — both
   already committed on local `main`, unreleased — plus the tier ruling (0869, done in 2.19.0).
4. One-click completeness: console TUI release binaries
   ([0876](planned/app-surfaces/0876_gateway_console_tui_release_binaries.md)); the Assistant
   sign-in handover is done ([0875](completed/0875_assistant_one_time_sign_in_handover.md), 2026-09-26,
   released in abstractassistant 0.6.0); the `allow_engine_install` switch
   ([0858](deprecated/0858_console_toggle_for_allow_engine_install.md), withdrawn 2026-10-29: the administrator installs engines), Linux `evdev`
   ([0881](planned/app-surfaces/0881_assistant_linux_input_dependency_with_wheels.md)), compiled
   packages out of the default extras ([0861](planned/0861_compiled_packages_out_of_the_default_extras.md)).
5. Release tooling: planner scratch discovery ([0871](planned/0871_release_planner_must_skip_scratch_trees.md)),
   ADR-0034 order ([0860](planned/0860_adr_0034_release_order_from_the_inventory_tiers.md)), test
   isolation for the remaining packages ([0849](planned/0849_test_suites_must_not_reach_the_operators_live_stack.md)),
   backlog normalization ([0889](planned/0889_normalize_the_legacy_root_backlog.md)).
6. Wave 2026-09-25/26 (missions; completed records 0906–0915, release 0921): release step 0890 (done on wave 2, above);
   security follow-up [0892](proposed/0892_gateway_tool_deny_list_gaps_and_launch_folder_trust_for_non_admins.md)
   (two of its three gaps closed 2026-09-26; still open: shell confinement 0232, `.netrc`/`.docker`,
   operator ruling on launch-folder trust for remote non-admins); operator gate
   [0904](proposed/0904_refresh_the_audit_only_seat_missions.md) (stale "AUDIT ONLY" seat texts); a
   review of the gateway commits after REVIEW/19 (`3d3eac3` … `288f29f`) is not on disk (see 0915);
   the rest are proposed (0891, 0893–0898, 0902, 0903, 0905; 0901 promoted to planned 2026-09-28). Evidence: `untracked/missions-2026-09-25/`.

Longer-running architecture work (unchanged since before the waves):

1. Finish the second wave of the Core/Runtime route substrate: direct Core, local Runtime, remote Runtime, and Core server must consume the same resolved-route semantics and denial rules.
2. Lock the Gateway action-descriptor contract over the implemented Core `request/output` and Runtime `resolved_actions` substrate instead of letting clients keep private capability taxonomies.
3. Formalize the replayable Gateway session/action envelope on top of Runtime `history_bundle` and `resolved_actions` so capability-aware runs stay explainable across lightweight apps.
4. Align Gateway-first apps and Flow authoring on the same durable action/replay handoff instead of app-local multimodal routers, semantic caches, or transport-specific heuristics.
5. Close current coverage gaps such as `generate_sound` and define the extension rules for future modalities like `scene3d`, characters, and environments, while keeping workflows as the product layer and AbstractCore as the lighter non-durable entrypoint.

## Active Planned Work

Office3d: [1182 — physical project rooms and camera transitions](planned/1182_office3d_project_rooms_and_camera_transitions.md), with project isolation and runtime lifecycle separate from visualization.

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 1171 | [The runtime drains the memory-task queue in turns and idle windows](planned/understanding-pass/1171_understanding_drain_in_turns_and_idle_windows.md) | Planned (P1; paused 2026-11-08) | Runtime draft 0869 + gateway 1013 drain parts; owner framework seat; contract verbatim, memory owner's eleven corrections as acceptance; state at pause: runtime untracked (13/20 green), gateway `5df15719` kept, visit drain reverted. |
| 1174 | [`@entity` in the desktop Assistant](planned/1174_at_entity_in_the_desktop_assistant_via_summon_into_session.md) | Completed 2026-11-11 (file still under planned/, move pending) | Built on the mentions contract (the summon design superseded): AbstractAssistant 0.19.0 prepared (0680108), unpublished until the operator's test and go. |
| 1179 | [Release wave: the understanding pass and the other local commits](planned/1179_release_wave_understanding_pass.md) | Planned (P1; in preparation, refresh 2026-11-10) | Refresh 2026-11-10 supersedes the 2026-11-09 draft: runtime → memory HARD (floor `4074406`, Stop fence), phase backend exists, paused drain gone; Core `8b970550` first and alone; voice `2b98d1e`; kit 0.9.27 / 0.9.11; memory after the fence; apps after the gateway is visible; root only after the validated matrix. |
| 1188 | [The entity probes its own runtime; personal ticks are real runtime runs](planned/1188_the_entity_probes_its_own_runtime_and_personal_ticks_are_real_runtime_runs.md) | Planned (HIGH; next release) | 1145 steps 3–4 (operator 2026-11-08 14:10); own time still runs home-direct (`life.py:2394`). |
| 1189 | [Inline `@mentions` in the composer text, badges, per-entity segments](planned/1189_inline_mentions_in_the_composer_text_with_badges_and_per_entity_segments.md) | Planned (P1; next wave) | Kit composer span model + overlay, message badges, gateway segments, app wiring: 19–27 h. A mention never queues a job unless the entity takes it (1187) or the guardian presses "leave as task". |
| 1190 | [The memory graph's whole-life access-count scale, served by the gateway](planned/1190_the_memory_graph_shows_whole_life_access_counts_served_by_the_gateway.md) | Planned (P2; next wave) | `GET /entities/{name}/attention` over memory's `compute_activation` + runtime facade + app; the app's window-based scale shipped (`a35e8f1`). |
| 1191 | [Shipped agent bundles bake 20 iterations; START_SUBWORKFLOW drops the ceiling](planned/1191_shipped_agent_bundles_bake_20_iterations_and_subworkflows_drop_the_ceiling.md) | Planned (P2; next wave) | Flow builders `RULED_MAX_ITERATIONS = 20`; gateway bundles 20/24; runtime copies the budget but not `max_iterations_ceiling` (`runtime.py:5281-5289`). Fresh-install seed `fa8286e2` mitigates. |
| 1116 | [Local CI gate, pre-push hook, strict-timing switches, and the eight flaky tests](planned/1116_local_ci_gate_hook_strict_timing_and_flaky_tests.md) | Planned (high) | ADR 0050 enforcement: `scripts/ci_local.sh` + `docs/ci-local.md`, opt-in pre-push hook, Core strict-timing switch, the eight timing tests behind every red main of 2026-11-03 rewritten; until then the skill's by-hand procedure is the gate. |
| 1102 | [Release wave 2026-11-03: coordination record](planned/1102_release_wave_2026_11_03_coordination.md) | Planned (in progress) | The swarm's memory for the root 0.12.1 wave: lanes, PRs, gates, state; updated at every milestone. |
| 1103 | [A gateway pause or restart never fails a run](completed/1103_gateway_pause_or_restart_never_fails_a_run.md) | Completed (AbstractRuntime 0.17.0, AbstractGateway 0.20.0) | Regression since gateway f6601e2b (2026-10-29): a polite stop failed in-flight model calls and marked runs failed; fixed by runtime `EffectInterrupted` + gateway raising it. Whether the type stays is the separate decision 1117. |
| 1104 | [Decision capability end to end, Core to Flow](completed/1104_decision_capability_end_to_end_core_to_flow.md) | Completed (abstractcore 2.33.0, PR #41) | Real-call pass/fail table from abstractcore generate through `/v1/decisions`, the runtime node and a Flow run; Core fixes. |
| 1105 | [Decision providers are first-class families; unknown families never "corrupt"](completed/1105_decision_providers_are_first_class_families_and_unknown_families_never_corrupt.md) | Completed (abstractcore 2.32.0 / 2.33.0) | `typesafe` rejected by the 2.32.0 loader, which wrote `.corrupt-*.bak` copies of the operator's config. |
| 1115 | [Idle unload of loaded models: 60 min by default, a kept-loaded model never unloads](completed/1115_model_idle_unload_default_60_min_lock_never.md) | Completed (Core 2.34.0, Runtime 0.18.0, Gateway 0.20.0; `vmmap` check follow-up) | Operator rulings 2026-11-03: default 60 min; `serve --model-idle-unload MINUTES` + stored `models.idle_unload_minutes` (flag > stored > default, 0 = never); Keep loaded never unloads and persists across restarts. Architect option C: Core reaper (ADR 0012), runtime setter, gateway setting/UI/lock persistence; open admission race U2; voice/image/music in phase 2. Supersedes 0895; answers 1076 Q2. |
| 1119 | [Digital identity: avatar, voice, fingerprint, track record and reputation per entity](planned/1119_digital_identity_avatar_voice_fingerprint_track_record_reputation.md) | Planned (high; ADR 0052 Proposed) | One `identity.json` per entity home (runtime-owned), a recorded deterministic default, `identity_ref` on runs, TTS, meets and public rows; track record and trust per task kind derived from existing records. |
| 1106 | [Sessions vs automation runs: one tag, reused everywhere](planned/1106_sessions_vs_automations_tag_reused_in_tray_and_every_list.md) | Planned (in progress) | Tray Conversations → Running listed automation occurrences; every list reads the gateway's tag. |
| 1107 | [Compare converts numeric text exactly when the other side is typed](completed/1107_compare_converts_numeric_text_exactly_when_the_other_side_is_typed.md) | Completed (AbstractRuntime 0.17.0) | Option B of the architect report; ADR 0049 §6 amendment. |
| 1099 | [Active and recent first, a folded Paused section, in every app](planned/1099_active_first_paused_section_all_clients.md) | Planned (merged everywhere 2026-11-02; release pending) | The gateway serves automations active-first by last activity, then paused, with `section`/`last_activity_at`/`paused_automations_count`; every app that lists automations or sessions draws that order with a folded Paused section. ADR 0048. Merged: gateway #90, UIC #50, Observer #17, Code #34, Assistant #41. |
| 1033 | [Hamlet voice routing and chat isolation](completed/1033_hamlet_voice_route_and_chat_isolation.md) | Completed 2026-10-18 | Router context leak fixed; corrected .15 deployed for this account, exact Hamlet WAV and ordinary-start selection verified. |
| 1032 | [iPhone timed expandable activity and voice incident trace](completed/1032_iphone_timed_expandable_activity.md) | Completed 2026-10-18 | Expandable public results, chronology and elapsed times; normal 0.6.14 (22) installed. |
| 1027 | [Restore media endpoint resolution and verify remote iPhone images](planned/1027_restore_media_endpoint_resolution_and_verify_remote_iphone_images.md) | Planned | P1. Runtime fix committed; published-version probe 6 red → 6 green, real remote voice passes. Release/deployment, exact selected dependency combination and live images/edit/reload proof remain open. |
| 1001 | [Operator decisions after the rounds 4–7 rework](planned/1001_operator_decisions_after_the_round_4_to_7_rework.md) | Planned (operator decision gate) | Apple STT default `large-v3-turbo` + Spoken language setting; mlx-whisper engine; build named per-user API keys (1000)?; admins reading API request bodies; token in browser storage; supervisor kill-on-probes default. |
| 1002 | [Follow-ups after the 0.10.0 release](completed/1002_follow_ups_after_the_0_10_0_release.md) | Completed 2026-10-08 (root 0.10.1) | All ten items shipped in the 0.10.1 wave (Linux nested sandbox green in CI, Read aloud hang + incident surface, browser_probe loopback origin, per-account default workflow, launcher flags, Assistant harness, TUI parity 9–13, kit icons, lockfile guard, ReAct format repair); leftovers in 1003. |
| 1003 | [Follow-ups after the 0.10.1 release](planned/1003_follow_ups_after_the_0_10_1_release.md) | Planned | Gateway console round-15 redesign (crate 0.16.0), Code TUI default workflow + /schedule Mailbox step, abstractcode-tui without origin, Flow run-window colours + late flow-start wiping the failed mark, runtime TMPDIR test, Windows coverage, cloning-probe tests skipped in CI, ACKNOWLEDGEMENTS gaps, upgrade re-run on 0.10.1, watchdog re-check under CPU load. |
| 1004 | [Follow-ups after rounds 15 to 17](planned/1004_follow_ups_after_rounds_15_to_17.md) | Planned | One abstracttui engine line (consoles 0.3 → 0.6, widget layer lifted into the engine), Code TUI sidebar / mouse-first model / one-form `/schedule` / file preview / `/docs`, NVIDIA CUDA STT manual check, af_supervisor banner (0848), last "viewer" wording, API refusing a prompt-less email automation, kit 0.8.7 speech hint, W6 F1, 80x24 automation detail, abstracttui select-mode test gaps, console SHOULD notes. |
| 1005 | [Web search failures lose their cause](planned/1005_web_search_failures_lose_their_cause.md) | Planned | Parallel search calls throttle themselves (runtime pool of 8 × ddgs metasearch), the HTML fallback reports DuckDuckGo's HTTP 202 bot challenge as "no results" with a wrong reinstall hint, and the runtime drops a JSON-string failure's payload so the agent sees only the bare error. A and B are small; C (throttling) needs an operator decision. |
| 1006 | [Simple interface ids](planned/1006_simple_interface_ids.md) | Planned | Rename every app-named interface id (`abstractcode.agent.v1`, `abstractassistant.agent.v1`, `abstractcode.goal.v1`, ...) to a role name (`runnable.v1`, `assistant.v1`, `goal.v1`, ...) in one wave across 10 repos, with a one-time data fix under `untracked/`. |
| 1007 | [Assistant (v1) interface follow-ups](planned/1007_assistant_interface_follow_ups.md) | Planned | The Assistant interface has optional per-modality provider/model pins since 2026-10-11; still open: voice (STT/TTS, language, voice), per-model settings, sound as provider/model pins, the generated media on On Flow End. |
| 1011 | [Reasoning level on the Runnable and Assistant interfaces](planned/1011_reasoning_level_on_runnable_interfaces.md) | Planned | Optional On Flow Start pin `thinking` (label "reasoning"), seeded by the runtime from the caller's `_runtime.thinking` (what every host already sends), shown as a select in the Run window; lets a flow show and route the level. No host or gateway change. |
| 1013 | [Flow-step records](planned/1013_flow_step_records.md) | Planned (2 adversarial reviews required) | Opt-in `abstract.flow_step` ledger records for VisualFlow control/state nodes (Sequence, loops, If/Else, Switch, Set Variable(s), Loop Limit, Add to List): branch, stack, item i/n, bounded summaries; also what the run spotlight trail needs (case 2, 2026-10-12: ForEach never lit); never an answer-shaped record; consumer guards in gateway metrics/excerpt, Observer, Code web. Dry run GO-with-changes (`untracked/flow-step-dry-run/`). |
| 1014 | [Run window tree from flow-step records](planned/1014_run_window_tree_from_flow_steps.md) | Planned (after 1013; 2 adversarial reviews required) | AbstractFlow builds the run tree by replaying the control stack: real Sequence branches (no false "Pending…"), ForEach items "Item k/n", If/Else and Set Variable rows; old runs keep the current grouping. |
| 0999 | [Follow-ups after the rounds 4–7 console and app rework](planned/0999_follow_ups_after_the_round_4_to_7_console_and_app_rework.md) | Planned | 19 non-blocking findings from the rounds 4–7 gates (e2e races, non-idempotent live tests, core structured-output validator test, kit touch label, TUI parity gaps) and the 0.10.0 release-prep checks (pre-tag version grep, app relock after the kit publish, supervisor branch, islands/theme re-sync). |
| 0994 | [Follow-ups after the 0.7.2 release](planned/0994_follow_ups_after_0_7_2_release.md) | Planned | Items 29–54 after root 0.7.2. Completed in 0.8.0 (close on publication): installer never-fail (29), stored port (30, D-A), old-install options (31, D-C), unknown core keys (32, D-B), resume nudge (33), Node install race (34), startup stop (35), flakes (37), Docker tags (38), pause during backoff (40), kit type scale (41), secure context (43), manifest (44), proxy sign-in 403 (45), `/files/read` (49). Open: 36, 39, 42, 46, 47, 48, 50, 51 (Assistant test segfault), 52 (Telegram bridge setting), 53 (llms copies), 54 (site screenshots); round 3 (2026-10-01): 67 thin-client principle (→ 0993), 68 no env settings + shared kit pickers, 69 contract tests never probe remote providers, 70 Code web 0.9.1 + gateway 0.10.1 session-bleed patches (no fix claim before publication), 71 future 0997/0998. |
| 0993 | [One ledger replay, many views](planned/0993_one_ledger_replay_many_views.md) | Planned (high) | Clients rebuild run state their own way (live SSE vs. history bundle vs. snapshots); the 2026-09-29 approval gate showed only in the originating client. One replay contract + conformance suite for every client. Use case 2026-10-01: thin clients hold no run-input state (the Code web 0.9.0 cross-session attachment bleed); clients to audit listed. |
| 0992 | [Per-user email accounts and notifications](planned/0992_per_user_email_accounts_and_notifications.md) | Planned (high) | Design + plan, no code: typed mail library and encrypted account store in Core; one mailbox per principal in its gateway plane (`/me/email`, web console + TUI); `email.received@1` trigger on the 0929 inbox; notification dispatcher with durable outbox and rate limits. Found: TLS unverified on every IMAP/SMTP connection, the default automation grant lets an agent email any address, the email bridge never starts under multi-user auth. 12 operator decisions open. |
| 0991 | [Model residency and GPU memory management](planned/0991_model_residency_and_gpu_memory_management.md) | Planned (high) | Machine-resource orchestration umbrella, refreshed 2026-10-31: Core-owned admission/scheduling and Runtime/Gateway relay; shared weights and pool borrowing implemented. Remaining queue controls/replay, embedding/text reservation order, cross-engine memory coverage and integrated proof link Core 0870/0872, Runtime 0866, Gateway 0978 and root 1064. September fixes retained as history. |
| 0990 | [Seamless vLLM Engines card](planned/0990_seamless_vllm_engine_card.md) | Planned | No-sudo toolchain (ziglang wheel as Triton `CC`, `-l:` rewrite, hermetic glibc target), gateway-supervised `vllm serve` on a free loopback port, per-cc flags (TRITON_ATTN < 8.0, FlashInfer sampler off), NVML memory budget; measured on Turing: 75 s first start, 35 s warm, 85 tok/s (Qwen3-1.7B). |
| 0989 | [NVIDIA test machines for the Linux and Windows installs](planned/0989_nvidia_test_machines_for_linux_and_windows_installs.md) | Planned (high) | No NVIDIA hardware: one-off AWS g4dn.xlarge session (~$5–10) vs OVHcloud GPU vs GitHub GPU runners (needs an org on Team). |
| 0988 | [The `gpu` setting on Windows + NVIDIA](planned/0988_gpu_setting_on_windows_nvidia.md) | Planned (high) | Windows gpu installs CPU torch today and `abstractcore[gpu]` does not resolve (vLLM, llama.cpp, sd.cpp); CUDA stack choice from the driver, prebuilt llama wheels, markers, live progress. |
| 0987 | [Follow-ups after the 0.6.2 release](planned/0987_follow_ups_after_0_6_2_release.md) | Planned | Non-blocking gate findings from abstractvision 0.3.31, abstractcore 2.19.0 and root 0.6.2 (video metadata, hints, GPU-limit assumption, flaky cancel test, site flips). |
| 0935 | [Windows uninstall purge: silent failure, missing locations](planned/0935_windows_uninstall_purge_silent_failure_and_missing_locations.md) | Planned (not started) | `install.ps1` purge uses `-ErrorAction SilentlyContinue` and removes only the gateway data dir; port the 0934 fix. |
| 0933 | [Gateway split mode: live-delta file tail misses the final line](planned/0933_gateway_live_delta_file_tail_misses_final_line_in_split_mode.md) | Planned (not started; pre-existing) | `_FileTail.read_lines` can close before the last line (`delta_end`); flaky test on CI; read once more before closing. |
| 0937 | [Automations: store-level exact-key lookups and read performance](planned/0937_automations_store_level_exact_key_lookups_and_read_performance.md) | Planned | Review 45 M2: `list_attention` / `automation_records` about 0.3 s at 10k occurrences, and a JSONL key scan on every decision; do it with runtime 0047. |
| 0938 | [`Runtime.start` on duck-typed stores](planned/0938_runtime_start_session_starts_on_duck_typed_stores_documented_and_refused.md) | Planned | A store with no index is refused (documented). An index without `session_kind` would attribute nothing (fail open, by reading); add a capability probe. |
| 0939 | [JSON run store recency follows `updated_at`, not mtime](planned/0939_json_run_store_recency_order_follows_updated_at_not_mtime.md) | Planned | Review 43 F5: a restored backup reorders `list_run_index` windows (turn roots, growing history). |
| 0940 | [Observer Automate form refuses server-owned input keys](planned/0940_observer_automate_form_refuses_server_owned_input_keys.md) | Planned | Review 54 O-2: the gateway allowlist (R52-1) removes the harm; the form must still say which typed keys will not be sent. |
| 0942 | [One gateway-stored archive/hide semantic for sessions and automations](planned/0942_unified_hide_and_archive_semantics_for_sessions_and_automations_across_clients.md) | Planned (operator ruling 2026-09-27) | Archive hides and stops, never deletes; unarchive; `/runs`/`/automations` `archived=` filters; the same action/words in every client; no per-client hidden lists. |
| 0944 | [MiniMax-H3 local video on MLX-Gen](planned/0944_minimax_h3_local_video_on_mlx_gen.md) | Planned (next wave, BEFORE core ships) | AbstractVision `minimax-h3` family + AbstractCore per-artifact `allow_patterns` (134 GiB of a 498 GB repo); 128 GiB Macs. |
| 0945 | [Cloud MiniMax video backend](planned/0945_minimax_cloud_video_backend.md) | Planned (next wave) | Async task/poll/fetch provider for `output.video`: the video option for non-Apple hosts. |
| 0929 | [Automations v2: external triggers, durable inbox](planned/0929_automations_v2_external_triggers_durable_inbox.md) | Planned (0928 released with root 0.5.0) | Generic `event` source + `run.finished/failed` chaining with reliable admission. |
| 0951 | [Apps under `/apps/<id>/` share one origin: defense in depth](planned/0951_apps_proxy_same_origin_trust_domain.md) | Planned (wave-2 follow-up) | Per-app origins or CSP/sandboxing; today one trust domain by design. |
| 0952 | [npm trusted publisher for `@abstractframework/monitor-memory`](completed/0952_monitor_memory_npm_trusted_publisher.md) | Completed 2026-09-28 | Operator added the publisher; 0.1.10 published by re-running the v0.1.15 release job. Not a duplicate of monitor-active-memory. |
| 0953 | [AbstractMusic says which backends are remote](planned/0953_abstractmusic_remote_backend_status_api.md) | Planned | Replaces Core 2.18.0's interim key-name music guard. |
| 0954 | [Every-route key test from schemas, every POST](planned/0954_core_every_route_key_test_from_schemas.md) | Planned | Core test uses hand-written bodies on a subset of routes. |
| 0955 | [Discovery sends the caller key to every checked provider](completed/0955_core_discovery_caller_key_fan_out.md) | Completed (abstractcore 2.34.0, PR #49) | Scope the caller key to the named provider. |
| 0956 | [Config manager env restore across instances](planned/0956_core_config_manager_env_restore_across_instances.md) | Planned | Settings exported by one instance leak to the next. |
| 0957 | [Run chat grounding: selection instead of fixed caps](planned/0957_gateway_run_chat_grounding_selection.md) | Planned (ADR-0026) | 180k context, 2,400 chars per prompt/response, 20 tool calls, first 30 / last 90 records. |
| 0958 | [Gateway's remaining bounds under ADR-0026](planned/0958_gateway_remaining_bounds_under_adr_0026.md) | Planned | Skill 16k, search excerpt 240, `instruction_max_chars` 400, email clamps, batch 1.8M, report 80k, template 250k, draft 400k. |
| 0959 | [co-scientist figure title/caption cut](planned/0959_co_scientist_figure_title_and_caption_cut.md) | Planned (ADR-0026) | 110/300-character cut of model output. |
| 0960 | [Shipped memory budgets and flow-document field lengths](planned/0960_shipped_flow_memory_budgets_and_document_field_lengths.md) | Planned (ADR-0026) | ltm-ai-kg budgets; flow-doc field lengths. |
| 0961 | [Agent 200k tool-result clamp](planned/0961_agent_200k_tool_result_clamp_decision.md) | Planned (OPERATOR DECISION GATE) | Per message, every role, every call (not only tool results); from the 2026-08-01 poisoned-session incident. Options: remove, keep as the one exception, or a model-aware bound. |
| 0977 | [Agent payload seam stringifies multimodal content](planned/0977_agent_payload_seam_stringifies_multimodal_content.md) | Planned (bug, low) | Only reachable via image parts in a hand-built `/runs/start` transcript (apps use attachments, where the vision fallback works); fix: turn those parts into attachments at the gateway. |
| 0978 | [Automation failures name the cause and the fix](planned/0978_automation_failures_name_the_cause_and_fix.md) | Planned (high) | Operator example: expired `airelays` key showed only "HTTP 401 … see the run ledger"; classify provider errors, fail fast on auth, name profile + fix, needs-attention state, grouped notice. |
| 0979 | [abstracttui: clear the screen before leaving the alternate screen](planned/0979_abstracttui_clear_screen_before_leaving_the_alternate_screen.md) | Planned (low) | Phone SSH clients keep the last frame in scrollback (the "duplicated header"); `ESC[2J ESC[H` before `ESC[?1049l`. |
| 0962 | [Canonical pointer fixtures gain a mode case](planned/0962_canonical_gateway_pointer_fixtures_mode_case.md) | Planned (next AbstractUIC release) | Every reader refuses other-user-writable pointers; the shared table has no case. |
| 0964 | [Entity docs assistant 404](planned/0964_entity_docs_assistant_404.md) | Planned | Move to the Observer's docs-qa pattern. |
| 0965 | [One TS history-window helper in ui-kit](planned/0965_history_window_helper_in_ui_kit.md) | Planned | Replace per-app `len/4` / per-message fold copies. |
| 0966 | [Apps CI pins the AbstractUIC ref](planned/0966_apps_ci_pins_the_abstractuic_ref.md) | Planned | Flow, Continuum, Entity clone the default branch. |
| 0967 | [Assistant palette SIGSEGV flake](planned/0967_assistant_palette_sigsegv_flake.md) | Planned | Seen once under two parallel suites. |
| 0968 | [Voice follow-ups after 0.13.0](planned/0968_voice_follow_ups_after_0_13_0.md) | Planned | openai-compatible/auto raise, `provider:model` message, Qwen3-TTS status vs Transformers, floors 5.4 vs 5.9. The runtime `unavailable_reason` point is done (runtime 0.7.0, raising engines in 0.18.3). |
| 0969 | [Core doc: stale "unreleased" line](completed/0969_core_native_mlx_runtime_doc_stale_unreleased_line.md) | Completed (abstractcore 2.34.0, PR #49) | `docs/native-mlx-runtime.md:113`. |
| 0970 | [Observer: Archive wraps at narrow widths](planned/0970_observer_narrow_width_archive_wrap.md) | Planned | Row action group layout. |
| 0971 | [Gateway consoles: automations inventory](planned/0971_gateway_console_automations_inventory.md) | Planned (split from 0930) | Admin inventory with pause/resume/archive in both consoles. |
| 0972 | [Continuum team page loads at most 200 messages](planned/0972_continuum_team_page_200_message_page.md) | Planned (ADR-0026) | `PAGE_LIMIT = 200` without load-earlier. |
| 0973 | [Entity `/app/host` LAN address behind the proxy](planned/0973_entity_app_host_lan_ip_behind_the_proxy.md) | Planned | Exposes the LAN IPv4 to any viewer through `/apps/entity/`. |
| 0974 | [Flow release workflow runs no npm tests](planned/0974_flow_release_workflow_runs_no_npm_test.md) | Planned | CI tests, release does not. |
| 0975 | [AbstractCode: legacy env wording, e2e sibling-repo fixture](planned/0975_abstractcode_release_follow_ups_wording_and_e2e_fixtures.md) | Planned | 0.7.0 gate findings. |
| 0901 | [Code web: delete the legacy `src/ui/app.tsx`, `storage.ts`, `run_input.ts`](planned/0901_code_web_delete_the_legacy_ui_app.md) | Planned (promoted 2026-09-28) | Still edited by mistake in wave 2 (`227e000`); imported by nothing. |
| 0850 | [Redesign the unresolvable `abstractcore[all]` extra](planned/0850_abstractcore_all_extra_is_unresolvable.md) | Planned (not started; still open in abstractcore 2.15.1) | MLX (transformers>=5, llguidance>=1.7) and vLLM <=0.19 (transformers<5) cannot share one extra; vLLM 0.30 needs openai>=2.25 vs the `openai<2` pin. Root profiles unaffected. |
| 0852 | [Harmonize install-profile extras on `apple` / `gpu`](planned/0852_harmonize_install_profile_extras_naming.md) | Planned (not started; the 0.2.0 wave kept the existing extras) | After 0.1.12: rename `all-apple`/`all-gpu` to `apple`/`gpu` in core, voice, vision, music, memory, 3d with one-release aliases; dependents and root move in the same wave. |
| 0856 | [Validate the Windows bootstrap and gateway service on real machines](planned/0856_validate_windows_bootstrap_on_real_machines.md) | Planned (not started; 0.3.x changed `install.ps1` with read review only) | `install.ps1` has CI (`windows-latest`, `-NoService`) and container parse/dry-run evidence only; validate PS 5.1/7 on Windows 10 22H2 and 11 (x64/ARM64), the Startup service entry, winget installs, NTFS token permissions. |
| 0858 | [Console toggle for `allow_engine_install`](deprecated/0858_console_toggle_for_allow_engine_install.md) | Deprecated 2026-10-29 (operator ruling) | Engines are installed once per computer by the administrator and shared by every user; no console switch (AbstractGateway #73 removes #49's). |
| 0859 | [Launcher port defaults match the stack map](planned/0859_launcher_port_defaults_match_the_stack_map.md) | Planned | `apps_common.sh` / `gateway-flow*.sh` defaults differ from the stack map the gateway adopted in 0.4.1; `local_pythonpath` is stale; then retire the gateway's legacy probe ports 3000/3007. |
| 0860 | [ADR-0034: release order from the inventory tiers](planned/0860_adr_0034_release_order_from_the_inventory_tiers.md) | Planned | The ADR's hand-written order is stale (core and runtime in one tier; the 2026-09-24 patch wave had to run core → runtime → gateway → root); `scripts/lib/packages.txt` + `deps.sh` are authoritative. |
| 0861 | [Compiled packages out of the default `all-apple` / `all-gpu` extras](planned/0861_compiled_packages_out_of_the_default_extras.md) | Planned | `llama-cpp-python`, `stable-diffusion-cpp-python`, `aec-audio-processing` are source-only on PyPI; the pip route needs a compiler until they become opt-in (later wave, owner decision 2026-09-24). |
| 0848 | [Supervisor must not blame model inference for a blocked gateway](planned/0848_supervisor_must_not_blame_inference_for_a_blocked_gateway.md) | Planned (not started) | The unhealthy banner asserts a cause it cannot observe; it was wrong 4/4 on 2026-09-17 (the cause was a workflow publish rebuilding the host on the event loop). Point at `runtime/audit_log.jsonl` and the ledgers. |
| 0849 | [Test suites must not reach the operator's live stack](planned/0849_test_suites_must_not_reach_the_operators_live_stack.md) | Planned (abstractassistant, abstractcore, abstractgateway guarded; runtime, agent and the rest open) | An assistant GUI test republished the live gateway's managed workflow twice, costing two ~60 s stalls. Core and gateway slice done 2026-09-24 ([0866](completed/0866_test_isolation_in_abstractcore_and_abstractgateway.md)); audit the remaining packages. |
| 0142 | [Gateway tenant isolation and shared runtime design](planned/0142_gateway_tenant_isolation_and_shared_runtime.md) | Planned | Define and implement tenant-aware Gateway/Runtime isolation; current shared Gateway deployments are single-user or trusted-cohort only. |
| 076 | [OpenAI Responses API integration](planned/076_openai_responses_api_integration.md) | Planned | Define a true Core Server `/v1/responses` contract, use native Responses transports where available, and require Core-owned first-class Responses adapters for MLX, HuggingFace, Anthropic, and non-native endpoint profiles. |
| 0143 | [Shared Gateway per-principal runtime router](planned/0143_shared_gateway_per_principal_runtime_router.md) | In progress | Gateway principal auth, admin user CRUD, per-principal GatewayService routing, and Flow browser-session routing landed; broader app auth and route-family isolation remain open. |
| 0145-0153 | [Gateway control plane track](planned/gateway-control-plane/README.md) | Planned | Gateway-owned admin/account/config/workflow-permission control plane; starts with responsibility, RBAC, and browser-session contracts before broad UI/app migration. |
| 0164 | [Gateway Docker GHCR deployment track](planned/0164_gateway_docker_ghcr_deployment_track.md) | In progress | Align Gateway containers with ADR-0033/0034: `ghcr.io/lpalbou/abstractgateway` light/GPU tags, user-auth bootstrap, `/data` volume, PyPI-based image builds, and Docker docs. |
| 0166 | [Gateway local user-auth bootstrap UX](planned/0166_gateway_local_user_auth_bootstrap_ux.md) | In progress | Native `abstractgateway serve` should match Docker by creating/printing the `default/admin` browser-login token path when user auth is enabled. |
| 0167 | [Gateway provider connection setup console](planned/0167_gateway_provider_connection_setup_console.md) | In progress | Providers tab now owns endpoint URL/key setup with Test/Confirm modals; Defaults now maps capability routes only to configured provider connections and discovered models. |
| 0168 | [Abstract release root profile pin guard](planned/0168_release_skill_root_profile_pin_guard.md) | In progress | Tighten the `abstract-release` skill so partial lower-package releases cannot silently leave root pins/docs behind. |
| 0179 | [LLM and Agent model input artifacts](planned/0179_llm_agent_model_input_artifacts.md) | Planned | Add first-class Flow model-input artifact-list authoring for LLM Call and Agent nodes, lowering ordered refs to Runtime media/context attachments while preserving Gateway artifact validation and Core route compatibility. |
| 0182-0186 | [VisualFlow recursion budget track](planned/visualflow-recursion-budget/README.md) | Planned | Runtime-enforced recursive Subflow budget defaulting to 3, Flow cycle detection and controls, Gateway observability, a separate same-flow feedback-loop budget, and ADR/docs/vocabulary cleanup. |
| 0200 | [Gateway experimental NVIDIA image publish fix](planned/0200_gateway_experimental_nvidia_image_publish_fix.md) | Planned | Repair the experimental NVIDIA Gateway image path so GHCR GPU tags publish for real instead of remaining best-effort release attempts. |
| 0201-0207,0209-0210 | [Multimodal capability projection and workflow-callability track](planned/multimodal-capability-projection/README.md) | In progress | The first Core/Runtime substrate wave is landed: Core `request=` + resolved-route metadata and Runtime `resolved_actions` export. Gateway descriptors, replay envelopes, and client adoption still remain. |
| 0212-0222 | [Agency parity track (Codex-0.89 gaps)](planned/agency-parity/README.md) | In progress | Implemented + tested: 0212 (prefix-cache stability), 0213 (context fidelity/thought retention), 0214 (parallel read-only tools), 0216 (edit_file safety + CRLF/dash-line follow-ups), 0217 (verifier + update_plan + inject_guidance + default RetryPolicy), 039 (arg coercion + PEP-563 schema-type fix), 0215 engine + generalized output offload, 0220 (persistent-shell tools — opt-in, approval-gated, live-verified on OVH gpt-oss-120b). LIVE evidence recorded 2026-07-08 (track README "Live evidence"): prefix stability 12/12 + OpenAI cached_tokens 60.9%, thought retention, 2.09× parallel tools, verifier live catch, edit_file traps 3/3. Remaining: 0218 (design-first context-budget survival), 0219 (retrieval/project memory — owned elsewhere), unified prompt-caching strategy (0221). ADR-0026 binding: no lossy truncation in the loop. |
| 0232 | [Sandbox `execute_command` and fix workspace path containment](planned/0232_execute_command_sandboxing_and_workspace_path_containment.md) | Planned | P0 security. `execute_command` is raw `sh -c` with the full inherited environment and no filesystem containment, so a `write_file` refused by `workspace_only` succeeds via shell heredoc (observed live 2026-07-30); `~/.abstractcode/gateway.json` and `~/.codex/auth.json` are readable, subsuming the `fetch_url` approval gate. Path containment is string-based, so case-variant and Unicode-NFD denylist bypasses work on APFS and `workspace_allowed_paths` pointing at the workspaces base exposes 1,746 sibling workspaces. Proposes fail-loud workspace clamping, identity-based (`st_dev`,`st_ino`) containment with `openat`+`O_NOFOLLOW`, per-invocation OS sandbox (sandbox-exec/bubblewrap) with container fallback, environment scrubbing, and approval tiering that forbids auto-approving `execute_command` while unsandboxed. |
| 0868 | [Sign and notarize the Mac installer](planned/0868_sign_and_notarize_the_mac_installer.md) | Planned (owner action: Developer ID) | The `.pkg` on releases v0.3.0/v0.3.1 is unsigned; sign, notarize, staple, replace the asset, then update the nine doc places that teach **Open Anyway**. |
| 0870 | [Operator rulings for gateway roles (0862)](planned/0870_operator_rulings_for_gateway_roles_0862.md) | Planned (operator decision gate) | Viewer role? Members configure their own entities? Require or prompt for a member account off localhost? |
| 0871 | [Release planner must skip scratch trees](planned/0871_release_planner_must_skip_scratch_trees.md) | Planned | `abstract_release_plan.py` walks `untracked/`, worktrees and runtime workspaces; scratch package copies can pollute a plan. |
| 0872 | [Runtime `MODELS_ENGINES_MIN_ABSTRACTCORE` floor](completed/0872_runtime_models_engines_floor_matches_the_cancel_signature.md) | Completed (constant 2.16.0; test clause not adopted, see the item) | Constant says 2.14.0; the 0.4.34 cancel signature needs 2.15.1 (pyproject floor already 2.15.1). |
| 0873 | [Root launchers stop exporting legacy backlog env](completed/0873_root_launchers_stop_exporting_legacy_backlog_env.md) | Completed (2026-10-07, round 14: serve flags) | `ABSTRACTGATEWAY_TRIAGE_REPO_ROOT` / `BACKLOG_EXEC_RUNNER` are stored settings since gateway 0.4.1; Continuum labels the exports "environment (legacy)". |
| 0874 | [Core default MLX model id names a missing repo](completed/0874_core_default_mlx_model_id_names_a_missing_repo.md) | Completed (abstractcore 2.15.2) | `mlx-community/Qwen3-4B` does not exist; `…-4bit` does. |
| 0889 | [Normalize the legacy root backlog](planned/0889_normalize_the_legacy_root_backlog.md) | Planned | 24 stale planned copies of completed items, 231 non-`NNNN_` filenames, reused IDs; blocks reliable counts. |
| 0876-0881 | [App surfaces track](planned/app-surfaces/README.md) | Planned | Seams between the gateway's apps manager and each app (console TUI binaries, Continuum flags/seat/dev port, Entity dead variable, Linux `evdev`). 0875 completed 2026-09-26. |
| 0882-0888 | [Docs hygiene track](planned/docs-hygiene/README.md) | Planned | Code-vs-docs conflicts and publishing gaps from the 2026-09-25 coredoc pass. |

## App Surfaces Planned Track

Track README: [planned/app-surfaces/README.md](planned/app-surfaces/README.md). 0875 moved to
[completed](completed/0875_assistant_one_time_sign_in_handover.md) on 2026-09-26.

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0876 | [Gateway console TUI release binaries](planned/app-surfaces/0876_gateway_console_tui_release_binaries.md) | Planned | crates.io only today; add binaries + `SHA256SUMS` like abstractcode so the console installs it in one click. |
| 0877 | [Continuum server settings as launch flags](planned/app-surfaces/0877_continuum_server_settings_as_launch_flags.md) | Planned | Env-only configuration; `--help` incomplete. |
| 0878 | [Continuum hub seat default is a personal name](planned/app-surfaces/0878_continuum_hub_seat_default_is_a_personal_name.md) | Planned | Default seat `laurent`. |
| 0879 | [App dev ports match the stack map](planned/app-surfaces/0879_app_dev_ports_match_the_stack_map.md) | Planned | Continuum dev on 3003 (Code's port, `--strictPort`), Entity dev on 3007; Flow standalone and dev on 3003 (added 2026-09-28). |
| 0880 | [Entity `ABSTRACTENTITY_OBSERVER_URL` is dead](planned/app-surfaces/0880_entity_observer_url_is_a_dead_variable.md) | Planned | Injected by the server and root launchers, read by nothing. |
| 0881 | [Assistant Linux input dependency with wheels](planned/app-surfaces/0881_assistant_linux_input_dependency_with_wheels.md) | Planned | `pynput` → `evdev` sdist on Linux; pre-existing gap in the root install matrix. |

## Docs Hygiene Planned Track

Track README: [planned/docs-hygiene/README.md](planned/docs-hygiene/README.md).

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0882 | [Core llms sources cover every user page](planned/docs-hygiene/0882_core_llms_sources_cover_every_user_page.md) | Planned (fix committed on local core `main`, unreleased) | 20 user pages were missing from `llms-full.txt` at 2.15.1. |
| 0883 | [Root llms-full generator file list](planned/docs-hygiene/0883_root_llms_full_generator_file_list.md) | Planned | Lacks troubleshooting, inlines 35 backlog/research files, no `--check`. |
| 0884 | [Gateway docs site excludes the backlog](planned/docs-hygiene/0884_gateway_docs_site_excludes_the_backlog.md) | Planned | `mkdocs.yml` has no `exclude_docs`; `docs/backlog/**` is public. |
| 0885 | [Gateway console ships no internal HTML comments](planned/docs-hygiene/0885_gateway_console_ships_no_internal_html_comments.md) | Planned | 35 comments in served console markup, some maintainer history. |
| 0886 | [Docs sites redeploy on main](planned/docs-hygiene/0886_docs_sites_redeploy_on_main.md) | Planned | Core site stale since 2026-05-27 (no deploy job); runtime/gateway deploy on tags only. |
| 0887 | [CHANGELOG histories without maintainer narrative](planned/docs-hygiene/0887_changelog_histories_without_maintainer_narrative.md) | Planned | ui-kit 0.1.9 history and Entity pre-release CHANGELOG. |
| 0888 | [Runtime ROADMAP is stale](planned/docs-hygiene/0888_runtime_roadmap_is_stale.md) | Planned | Says v0.4.2; dead backlog link. |

## Governance Planned Track

Runtime as the owned isolation layer; admin = a power, not an identity; admins read-only outside their runtime; entities as digital users; authorizations per (run, workflow). Created 2026-10-15 from a read-only audit of abstractgateway/abstractruntime against the operator's model (the audit table with file:line evidence, the "do not touch" list and 12 operator rulings are in [planned/governance/README.md](planned/governance/README.md)). Every item is an operator decision gate plus buildable P0 rows; adversarial review required before build.

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 1019 | [Admin identity and the gateway home](planned/governance/1019_admin_identity_and_gateway_home.md) | Planned (decision gate Q3/Q7/Q10/Q12) | Every admin owns a plane; the gateway home (users, sessions, audit, catalog, grants, MCP) holds no runs; admin views from the gateway home; one admin in single-user mode. Rows 1–5, 15. |
| 1020 | [Admins are read-only outside their runtime](planned/governance/1020_admin_read_only_outside_own_runtime.md) | Planned (P0 rows; decision gate Q1/Q2/Q11) | No token return for other accounts, no plane adoption/rebind/transfer, availability enforced at admission (no writes into users' planes), session workspaces read-only for admins, a closed audited unlock list, read-only ledgers. Rows 6–12. |
| 1021 | [Plane isolation that cannot be switched off](planned/governance/1021_plane_isolation_cannot_be_switched_off.md) | Planned (P0 conditional) | Other planes, auth and the audit log always denied whatever the switch/posture; prompt-cache key per plane and client keys stripped; shared KG path refused; MCP credentials per account + stdio sandboxed; no OS-login fallback; no unsandboxed mode in multi-user. Rows 13, 14, 16–18, 29. |
| 1022 | [Entities are digital users](planned/governance/1022_entities_are_digital_users.md) | Planned (P0 rows; decision gate Q4/Q5/Q6) | Own plane per entity with an owner pointer; owner = read-only + operational control; mind writes closed (entity proposes, owner approves); visitor check on visit turns; entity acts under its own principal and policy. Rows 19–24. |
| 1023 | [Authorization per (run, workflow)](planned/governance/1023_authorization_per_run_workflow.md) | Planned (decision gate Q8/Q9) | One signed authorization object per run = admin realm ∩ account default ∩ run request, folders AND tools; tool policy clamped; automation grants intersected (live: 64 tools auto-approved incl. execute_command); resolved workspace stored, never a placeholder; backlog runner inside the realm. Rows 25–28. |

## Gateway Control Plane Planned Track

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0145 | [Gateway admin console bootstrap](planned/gateway-control-plane/0145_gateway_admin_console_bootstrap.md) | In progress | Console v0 now serves `/console` with session sign-in, account/runtime summary, admin user management, optional email, create/delete confirmations, token rotation, and discovered provider/model defaults; richer runtime activity remains optional follow-up. |
| 0146 | [Gateway RBAC scope policy matrix](planned/gateway-control-plane/0146_gateway_rbac_scope_policy_matrix.md) | In progress | Central route-family policy gates operator/server-workspace/model-residency surfaces, runtime ids are tenant-unique, and the Alice/Bob matrix now covers runs, ledgers, artifacts, session artifacts, KG/session memory, private workflows, prompt-cache naming, runtime-scoped defaults, workspace helper denials, and discovery leak behavior. |
| 0147 | [Gateway per-principal config, secrets, and defaults](planned/gateway-control-plane/0147_gateway_per_principal_config_secrets_defaults.md) | In progress | Gateway-baseline plus per-user capability-default overlays and console UX landed; raw provider-secret storage/injection remains deliberately deferred pending a Core/Gateway secret boundary. |
| 0148 | [Gateway workflow registry ACLs](planned/gateway-control-plane/0148_gateway_workflow_registry_acl.md) | In progress | Immutable tenant catalog versions, admin default pointers, ACL APIs, explicit catalog scope, signed run-start/schedule policy, host-side catalog guards, ACL-aware catalog inspection, and discovery metadata landed; per-tool/workspace/secret policy intersection and UI remain. |
| 0150 | [Observer and Manager responsibility split](planned/gateway-control-plane/0150_observer_manager_responsibility_split.md) | Planned | Early containment audit to keep Observer focused on observability and admin/config ownership in Gateway/Gateway Console or later Manager surfaces. |
| 0153 | [Gateway browser session security contract](planned/gateway-control-plane/0153_gateway_browser_session_security_contract.md) | In progress | Gateway/Flow opaque browser sessions, CSRF, logout, token-rotation revocation, Code/Observer hosted proxy convergence, and HTTP/HTTPS/origin/expiry/logout/revocation cookie matrix tests landed. |

## VisualFlow Recursion Budget Planned Track

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0182 | [Runtime recursive subworkflow budget](planned/visualflow-recursion-budget/0182_runtime_recursive_subworkflow_budget.md) | Planned | Runtime owns recursive call detection at `START_SUBWORKFLOW`, with default 3 recursive calls and stable over-limit failure semantics. |
| 0183 | [Flow recursive Subflow analysis and controls](planned/visualflow-recursion-budget/0183_flow_recursive_subflow_analysis_and_controls.md) | Planned | AbstractFlow detects direct/mutual Subflow cycles, warns in preflight, and exposes synchronized recursive-call controls without enforcing execution. |
| 0184 | [Gateway recursion observability and runner coverage](planned/visualflow-recursion-budget/0184_gateway_recursion_observability_and_runner_coverage.md) | Planned | Gateway projects Runtime results, preserves ledger/history visibility, and tests no-stuck-parent behavior without owning enforcement. |
| 0185 | [VisualFlow feedback loop budget](planned/visualflow-recursion-budget/0185_visualflow_feedback_loop_budget.md) | Planned | Same-flow improvement loops get their own runtime-enforced feedback-cycle budget, separate from recursive Subflow calls and Agent iterations. |
| 0186 | [Recursion contract ADR, docs, and iteration vocabulary](planned/visualflow-recursion-budget/0186_recursion_contract_adr_docs_and_vocabulary.md) | Planned | Create or revise the durable ADR contract, document counting/defaults, and align labels such as Recursive Subflow calls, Agent loop iterations, and Feedback loop cycles. |

## Multimodal Capability Projection Planned Track

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0210 | [Core request/output contract and Gateway projection alignment](planned/multimodal-capability-projection/0210_core_request_output_contract_and_gateway_projection_alignment.md) | In progress | First-wave Core `request=` support, Core resolved-route metadata, reasoning-capable route defaults, and Runtime resolved-action export are landed; Gateway projection work remains. |
| 0201 | [Gateway action descriptor contract](planned/multimodal-capability-projection/0201_gateway_action_descriptor_contract.md) | Planned | Create the versioned Gateway-owned typed action contract and lock the durable boundary between Gateway actions, Core lower-level request/output semantics, tools, workflows, and canonical Runtime intent. |
| 0202 | [Gateway replayable session and action envelope](planned/multimodal-capability-projection/0202_gateway_replayable_session_and_action_envelope.md) | In progress | Runtime now exports `resolved_actions`; Gateway still needs to project the full portable decision/session envelope over that substrate. |
| 0207 | [Cross-client replayable action handoff](planned/multimodal-capability-projection/0207_cross_client_replayable_action_handoff.md) | Planned | Align live and replay consumers on the same bounded action handoff instead of forcing each lightweight app to reconstruct capability decisions locally. |
| 0203 | [Flow action descriptor alignment](planned/multimodal-capability-projection/0203_flow_action_descriptor_alignment.md) | Planned | Keep typed Flow media nodes but source availability, preflight, and task metadata from the shared action contract. |
| 0204 | [Runtime capability intent resolution and policy](planned/multimodal-capability-projection/0204_runtime_capability_intent_resolution_and_policy.md) | In progress | Runtime now derives and exports bounded resolved-action records from Core route metadata; broader action-policy and Gateway-fed action resolution remain. |
| 0205 | [Multimodal action coverage and future modality extension](planned/multimodal-capability-projection/0205_multimodal_action_coverage_and_future_modality_extension.md) | Planned | Close coverage gaps such as `generate_sound`, define route-backed truth rules like `voice_clone`, and set the extension rule for `scene3d` and later families. |
| 0209 | [Super-agent workflow-first adoption over the shared action/route substrate](planned/multimodal-capability-projection/0209_super_agent_workflow_adoption_over_shared_action_route_contract.md) | Planned | Align specialized orchestrator workflows with the shared action/route substrate while keeping `basic-agent` a simple baseline and avoiding private workflow-local routing logic. |

## Agency Parity Planned Track

Close flagship ReAct agent-loop gaps vs a Codex-CLI-0.89-class harness (quality + speed). ADR-0026 is
binding: no lossy truncation inside the loop. Source analysis:
`fable-opinions/agency_deep_dive_and_codex_comparison.md`.

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0212 | [ReAct prompt-prefix cache stability](planned/agency-parity/0212_react_prompt_prefix_cache_stability.md) | Done (tested) | Iteration/scratchpad/grounding moved out of the cached prefix; caching default-on. A/B: system prompt byte-stable across iterations (was growing). |
| 0213 | [ReAct context fidelity + thought retention](planned/agency-parity/0213_react_context_fidelity_thought_retention_dedup.md) | Done (tested) | Reasoning kept in the transcript; scratchpad no longer double-carried into the system prompt; ADR-0026 tags added. |
| 0214 | [Parallel read-only tool execution](planned/agency-parity/0214_parallel_readonly_tool_execution.md) | Done (tested) | Concurrent read-only batches (bounded pool), side-effects strictly sequential/ordered; timing proof. |
| 0215 | [Persistent exec session + output offload](planned/agency-parity/0215_persistent_exec_session_and_output_offload.md) | Done (engine + offload) | PTY shell engine (cwd/env/stdin/exit-code, hardened) + generalized output offload: stdout+stderr on any exit code, any tool's large string output, 50 MB retention cap, explicit >cap push-back notice (never silent). Tool exposure split to 0220. |
| 0216 | [edit_file safety + patch robustness](planned/agency-parity/0216_edit_file_safety_and_patch_robustness.md) | Done (tested) | Default single replacement + ambiguity fail; context-anchored diff; JSON/YAML parse-refuse. 33 tests. Follow-ups resolved 2026-07-08: CRLF preservation (dominant-style restore, mixed-endings note) + `-- `-deletion-line diff parse. +12 tests. |
| 0217 | [ReAct verifier/plan/steering/retry](planned/agency-parity/0217_react_verifier_plan_steering_and_retry.md) | Done (tested) | CodeAct verifier + update_plan wired into ReAct; gateway inject_guidance command; default RetryPolicy (llm=3, tools=1). |
| 0218 | [Interactive context-budget survival](planned/agency-parity/0218_interactive_context_budget_survival.md) | Planned (design-first) | num_ctx + typed overflow + eviction-to-artifact before any lossy summarization. |
| 0219 | [ReAct retrieval + project memory](planned/agency-parity/0219_react_retrieval_and_project_memory.md) | Planned (record only) | abstractmemory-backed recall + AGENTS.md loading; owned elsewhere. |
| 0220 | [Persistent shell tool exposure](planned/agency-parity/0220_persistent_shell_tool_exposure.md) | Done (tested + live) | `shell_exec`/`shell_write_stdin`/`shell_close`: opt-in (`ABSTRACT_ENABLE_SHELL_TOOLS`), approval-gated, run-id namespaced, terminal-hook teardown incl. cancel, non-durable with explicit new-session notice. 14 tests + live OVH gpt-oss-120b venv proof; A/B showed the one-shot arm silently polluting the wrong environment. |
| 0222 | [Mid-loop steering + soft interrupt](planned/agency-parity/0222_mid_loop_steering_and_soft_interrupt.md) | Design converged (TOP priority) | Type into a running loop + redirect/stop without cancel. 2 adversarial reviews folded (single-writer sidecar + vars watermark + in-loop drain hook + tree fan-out + wait semantics); Codex 1:1 verified; 21 required tests listed; hot-file handshake posted to runtime/gateway (commons 82). |
| 0221 | [Unified prompt-caching strategy](planned/agency-parity/0221_unified_prompt_caching_strategy.md) | Wave 1 done (live-verified) | Anthropic top-level cache_control was an ACTIVE cost increase (full-prompt write premium every call, zero reads — live-falsified); now an explicit breakpoint on the system head (write→read verified) + normalized `cached_input_tokens`/`cache_write_tokens` across Anthropic/OpenAI/compatible. Mechanism = provider class; registry = tuning values; endpoint quirks = profiles. Waves 2-3 planned. |
| 039 | [Tool argument type coercion](planned/039_tool_argument_type_coercion.md) | Done (tested) | Centralized schema-aware coercion at dispatch + PEP-563 schema-type inference fix. Both registry and runtime paths share it. |

## Runtime Artifact Observability Completed Track

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0198 | [Observer observability replay workbench](completed/runtime-artifact-observability/0198_observer_observability_replay_workbench.md) | Completed | Runtime history bundles now carry bounded replay artifact summaries and indexed best-effort session turns; Observer has a read-only Replay tab and Runtime Activity no longer exposes inline cancel controls. |
| 0197 | [Runtime artifact type OR filters and stable facets](completed/runtime-artifact-observability/0197_runtime_artifact_type_or_filter_facets.md) | Completed | Observer type chips now visibly combine with OR, selected results remain server-filtered, and chip counts come from the same non-type scope/search/date stats instead of the filtered result set. |
| 0194 | [Observer runtime activity monitor and wait actions](completed/runtime-artifact-observability/0194_observer_runtime_activity_monitor_and_wait_actions.md) | Completed | Runtime Activity now has explicit attention queues, a dense searchable/sortable run table, selected-run context/actions, direct cancel/stop, loaded-page count labeling, and offline/focus/responsive fixes. |
| 0193 | [Runtime artifact coredoc and explore skill](completed/runtime-artifact-observability/0193_runtime_artifact_coredoc_and_explore_skill.md) | Completed | Added Runtime artifact docs, root runtime-artifacts guide, package/root LLM updates, and a validated `runtime-explore` skill for bounded redacted investigations. |
| 0190 | [Media generation provenance and enrichment](completed/runtime-artifact-observability/0190_media_generation_provenance_and_enrichment.md) | Completed | Runtime/Gateway generated-media paths now store descriptors/structured metadata, preserve child projection provenance, redact sensitive metadata, and cover image/video/voice/music/transcript tests. |
| 0192 | [Observer canonical artifact explorer UI](completed/runtime-artifact-observability/0192_observer_canonical_artifact_explorer_ui.md) | Completed | Observer Runtime Artifact Explorer now consumes Gateway envelopes/stats, separates Voice/Music/Sound/Unclassified audio, shows server-backed counts/pages, previews content, and surfaces provenance/actions with explicit legacy labels. |
| 0191 | [Gateway artifact envelope, query, and provider traces](completed/runtime-artifact-observability/0191_gateway_artifact_envelope_query_and_provider_traces.md) | Completed | Gateway artifact search/list/detail now expose `artifact_envelope_v1`, exact stats/facets, bounded paging, access-action stats, action links, capability descriptors, and UI-safe `artifact_kind` filtering. |
| 0188 | [Artifact descriptor contract and ADR](completed/runtime-artifact-observability/0188_artifact_descriptor_contract_and_adr.md) | Completed | Added ADR-0036 and Runtime-owned `ArtifactDescriptor`/`ArtifactAccessStats` vocabulary with legacy projection and fallback labels. |
| 0189 | [Runtime artifact catalog and access stats](completed/runtime-artifact-observability/0189_runtime_artifact_catalog_and_access_stats.md) | Completed | Added descriptor-compatible Runtime metadata, explicit update/access APIs, exact counts/facets, filters, paging, and a repairable SQLite file-store catalog. |

## Active Proposed Work

Office3d: [1183 — specialty rooms and workflows](proposed/1183_office3d_specialty_rooms_and_workflows.md) explores development, mathematics, analysis, reports and articles after the room model is understood.
| [1075_note_routes_are_gateway_owned_no_package_brings_its_own_api.md](planned/1075_note_routes_are_gateway_owned_no_package_brings_its_own_api.md) | P1 (planned; operator confirmed 2026-10-29). All note routes live in the gateway, nicely organised, accessible to any app dealing with notes; no package brings its own API or server. Gateway owns `/api/gateway/note/...` over a runtime facade; the AbstractNote seam shrinks to registration; every route in the authorization table. |

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 1172 | [The entity names what a fact changes (`revise`), the ripple is drained, the wake cue says so](proposed/understanding-pass/1172_ripple_revise_election_and_wake_cue.md) | Proposed (P2, 2026-11-08) | Runtime draft 0870 over memory 0061; promote after 1171 and the ripple threshold calibration. |
| 1173 | [The `extraction` capability gets its consumer](proposed/understanding-pass/1173_extraction_capability_gets_its_consumer.md) | Proposed (P3, 2026-11-08) | Configurable (theforge on nerin), no caller; consumer = memory 0050/0051. |
| 1175 | [A "may visit" permission](proposed/1175_may_visit_permission_for_entities.md) | Proposed (P2, 2026-11-08) | Visit ≠ configure; prerequisite for mentions by non-creators and cross-gateway summons (1112); needs a ruling. |
| 1176 | [An entity as a conversation's responder](proposed/1176_an_entity_as_a_conversations_responder.md) | Proposed (P2, 2026-11-08) | `default_workflow = entity:<name>` → summon under the same session; next release. |
| 1177 | [Seat missions still say "AUDIT ONLY" while builds are directed](proposed/1177_seat_missions_still_say_audit_only_while_builds_are_directed.md) | Proposed (operator decision gate, 2026-11-08) | 17 sibling `CLAUDE.md` + root carry the September audit mission; only the operator can rewrite it. |
| 1186 | [Private means private from others, not from the owner](proposed/1186_private_means_private_from_others_not_from_the_owner.md) | Proposed (P2, operator decision gate: ping him before any build, 2026-11-09) | Operator: no privacy between an entity and its owner; enforced with other entities and users. Needs authored titles for private diary entries plus audience-aware recall; not in 0.13.1. |
| 1185 | [Every interaction forms a memory; sleep may fold or prune the empty ones](proposed/1185_every_interaction_forms_a_memory_and_sleep_may_fold_or_prune_the_empty_ones.md) | Proposed (P2, operator decision gate, 2026-11-09) | Operator ruling: every visit, work or own-time exchange forms 1+ memory (met today: one episode per turn); folding or pruning informationless ones during sleep is to be discussed. |
| 1101 | [Keep the computer awake while the gateway runs on Linux and Windows](proposed/1101_keep_awake_while_the_gateway_runs_linux_windows.md) | Proposed (2026-11-02) | macOS ships in AbstractGateway PR #91 (idle-sleep assertion while `serve` runs). Linux logind idle inhibitor, Windows `SetThreadExecutionState`. |
| 1100 | [Request logo permission from providers](proposed/1100_request_logo_permission_from_providers.md) | Proposed | Operator ruling 2026-11-02: logos only with permission, text badges meanwhile. Contacts, ready request text and acceptance for Anthropic, OVHcloud, Portkey, Ollama, DeepSeek, NVIDIA (and Google/Meta/Microsoft). |
| 1098 | [Typed voice block in the replay projection](proposed/1098_typed_voice_block_in_replay_projection.md) | Proposed (deferred by the operator 2026-11-02) | A typed per-turn `voice` block (dictation ref, playback refs from the TTS child runs) instead of erased facts, dictation provenance validated at `runs/start`, one runtime predicate re-exported by the gateway, client guards retired. ADR 0047. Reports under `untracked/voice-stall/`. Split 2026-11-03: which projection carries it is 1114. |
| 1114 | [One conversation projection: the replay view or the history bundle](proposed/1114_one_conversation_projection_replay_view_or_history_bundle.md) | Proposed (operator decision gate) | Split from 1098 (2026-11-03): 1098 as written renders every client from bundle turns, 0993/1065 from the replay view; choose one, write the ADR, re-scope 1098 and 1065. Council B B1/B4/B6. |
| 1120 | [How the digital identity is fed and evolves over time: external feedback first](proposed/1120_digital_identity_feeding_and_evolution_external_feedback.md) | Proposed (operator ruling 2026-11-04) | "Reputation requires external feedback, provided by users or other agents": ratings, agent assessments, colleague notes, the run assessment signal, recency, task kinds, cross-gateway. Until then the numbers are completion rates only, and every surface says so. |
| 1121 | [Kit voice picker: "Create a voice" folds below the picker, and plain labels](proposed/1121_kit_voice_picker_create_panel_below_and_plain_labels.md) | Proposed | ui-kit `voice_settings.tsx`: the create panel sat between the picker and Save, and "Speech provider / Speech model / Voice / profile" read as jargon (Entity #17 review). |
| 1122 | [Observer board: end-user copy in plain words (seven findings)](proposed/1122_observer_board_end_user_copy.md) | Proposed | "0 tk", "sleep" beside "idle", raw event names, "completed" over a failure, run ids, "(workflow unknown)", "Ledger"/"Runtime allowlist" (Observer #19 review). |
| 1123 | [Watch UI tests: one depends on the clock; four fail on the 42 mm simulator](proposed/1123_watch_ui_test_depends_on_the_clock_and_four_42mm_failures.md) | Proposed | `testAcceptedHumanGuidanceReturnsAfterLeavingAndReopeningTheConversation` passed until ~04:20 and fails since ~05:00 (the "QC" row is gone); plus four 42 mm failures that also fail on origin/main. |
| 1124 | [Read-aloud replay cache: synthesised audio kept per segment for 120 minutes](proposed/1124_tts_replay_cache_per_segment_with_ttl.md) | Proposed (later release) | Key = hash of segment text + voice identity; per-segment store; size cap + LRU + TTL 120 min; per account under the gateway data dir; a replay within the TTL makes no synthesis call. |
| 1125 | [AbstractAssistant: the theme refresh command runs and copies the kit's palette file](proposed/1125_assistant_theme_refresh_command_copies_the_kit_palette.md) | Proposed | `ui_themes --refresh` crashes (`NameError: THEME_SPECS`) and only reports drift; the pip wheel does not ship `assets/uic-theme.css` (only the .app and checkouts use it). |
| 1126 | [The install manifest's field reference moves to a user page (docs/api.md)](proposed/1126_install_manifest_field_reference_moves_to_api_md.md) | Proposed | `docs/api.md` and `docs/install.md` link `release-and-manifest.md`, an internal page no longer mirrored into llms-full, as the manifest's field reference. |
| 1127 | [Local gate: `--release-tag` skips the ci jobs already green on the same head; one gate per machine](proposed/1127_gate_release_tag_skips_green_ci_jobs_and_one_gate_per_machine.md) | Proposed | Reads the last completed run's summary for the commit; a machine-wide flock like the port and run locks. |
| 1128 | [AbstractGateway: tests that pass or fail by timing or coincidence, and two checks that check nothing](proposed/1128_gateway_flaky_tests_found_by_the_0_20_0_release_gate.md) | Proposed | Automations order (same-microsecond activity), process-wide `os.stat` count, perf install timeout, "8080" grepped across a manifest with a timestamp, the order test again and a wall-clock deny-list wait (red main 2026-11-05); the unasserted `abstractavatar` floor and the kit-islands pin's missing-tag fallback. |
| 1129 | [The avatar catalog's one style the Watch cannot draw (`iphone-weave`)](proposed/1129_avatar_style_without_a_watch_code.md) | Proposed | Decide: a Watch code in the next AbstractAvatar release, or a phone-only mark every client reads; a catalog test that no style has neither. |
| 1130 | [Context7 serves each package's current docs after every release](proposed/1130_context7_publishes_our_docs_after_each_release.md) | Proposed | One `context7.json` per repo (docs/, llms files; internal pages excluded), claimed; `POST /api/v1/refresh` after each publish with the key as a secret; branch-based, no per-tag refresh. |
| 1067 | [One-command server deployment](proposed/1067_one_command_server_deployment.md) | Proposed | `install.sh --server [--tailscale-funnel] [--gpu]`: the proven fresh-Linux sequence (installer, lingering, service enable, NVIDIA step, Tailscale + Funnel, gateway origins/proxy, first claim link) as one idempotent command that ends by printing the public address and the one-time sign-in link; docs/deploy-linux.md stays the manual baseline. |
| 1000 | [Named per-user API keys for the OpenAI API](proposed/1000_named_per_user_openai_api_keys.md) | Proposed | Endpoint-only keys per account (label, last used, fingerprint, revoke one by one) instead of the gateway token as the `/v1` key; removes the need to keep the token in browser storage. Build decision: gate 1001. |
| 1025 | [Cross-user read as a principal privilege](proposed/1025_cross_user_read_as_principal_privilege.md) | Proposed (decision gate: 4 questions) | Keep the hard deny for run tools (confused deputy); cross-user READ through gateway `/study/*` APIs with an `auditor` role, purpose-logged, k-threshold aggregates, exports as artifacts, archived planes readable (R5). 51 references in the governance evidence folder. |
| 1024 | [Requester attribution on every run](proposed/1024_requester_attribution.md) | Proposed (decision gate: 7 questions asked 2026-10-14) | `actor_id` is the runner selector, never the requester; a runtime-owned `_meta.requester` (user, tenant, source, fingerprint, server-derived `via`, `on_behalf_of`, deterministic `at`) stamped at the gateway's start funnel, inherited at all five child paths, indexed and projected; the Observer shows who asked; 7 % of existing runs back-fillable. Adversary: 2 P0 / 8 P1, GO-with-changes. |
| 1018 | [Loop-back out of a loop body grows the control stack](completed/1018_loop_back_out_of_a_loop_body_grows_the_control_stack.md) | 2026-10-15 | Moved from `proposed/`. Operator ruling: refuse at compile time. AbstractRuntime 0.10.0 refuses an execution wire that loops back out of a ForEach/For/While body with a sentence naming the wire and the loop; AbstractFlow 0.9.0's run checks say the same before Run or Publish. Released with root 0.11.0. |
| 1028 | [Approval emails a person can read and answer from the inbox](planned/1028_approval_emails_readable_with_actions.md) | Planned (high) | Branded, readable approval emails: context, time, the question or tool call with its arguments, Approve / Deny / Approve all or one button per choice as signed one-time links, one email per wait. Operator request 2026-10-18. |
| 1061 | [Session tool policy: no approval gate flash](planned/1061_session_tool_policy_no_approval_flash.md) | Planned (high) | "Approve all" / "approve this kind" held server-side per conversation (`/api/gateway/sessions/{id}/tool-policy`), clamped to the account's authorized tools, read by the runtime before any wait; an `abstract.tool_policy_decision` record instead of a gate. Runtime 0853, gateway 0946, panel-chat 0039, Assistant desktop; iPhone/watch (Assistant 1062) and AbstractCode follow. Operator report 2026-10-27. |
| 1063 | [Typed runs and sessions](planned/1063_typed_runs_and_sessions.md) | Planned (high) | One canonical `run_type` (conversation, docs, automation, occurrence, entity visit, scheduled, import, correction...) plus `origin.surface` (desktop, iPhone, watch, web...) stamped once at start, indexed, filterable on `/runs`, carried in `replay_view_v1`; replaces the three partial vocabularies (`session_kind`/`role`, gateway `session_kinds.json`, `_meta.origin.client`). Runtime 0858, gateway 0951; links 0993, 1059. |
| 1064 | [Concurrency correctness and benchmark](planned/1064_concurrency_correctness_and_benchmark.md) | Planned (high) | N users x M sessions on a real server: no cross-talk, gap-free ledger `seq`, complete SSE delivery, tool-policy isolation; reproducible p50/p95/p99, throughput and memory benchmark from the r13 harness and `bench_replay_view.py`. Gateway 0952; links 1060. |
| 1065 | [Replay view client migrations](planned/1065_replay_view_client_migrations.md) | Planned (high) | Every client and its state: panel-chat in progress (AbstractUIC 0040, worker branch); Code web, Assistant web, Observer, Entity, Continuum, Note web via panel-chat; Assistant desktop, iPhone/watch, Flow, Code terminal, Observer steps, consoles not started. Inventory: runtime 0854. |
| 1066 | [Environment variables become config settings](planned/1066_env_vars_become_config_settings_env_only_as_override.md) | Planned (high) | 304 names read (gateway 188, core 94, runtime 22), 75 covered by a setting; each gets a key in runtime_config.json / abstractcore.json / host-filled RuntimeSettings, env only as a visible override; 8 findings (UAT gate reads env directly, DEV_PREFER_SIBLINGS on by default, ...); operator decision: env overrides vs dm#194. |
| 1026 | [Installer app upgrade blind spots](completed/1026_installer_app_upgrade_blind_spots.md) | 2026-10-17 | `install.sh`/`install.ps1` apps step: wait for the gateway's boot and its starting apps, pass the data dir's token as `--token` (a shell `ABSTRACTGATEWAY_AUTH_TOKEN` got Unauthorized), update the gateway's install behind an outside copy and name that copy in the summary. Operator report: a remote upgrade moved the gateway, not Flow. Released with root 0.11.4. |
| 1009 | [Typed list variables](proposed/1009_typed_list_variables.md) | Proposed | Declare what a list variable holds (`array of object`) so the editor shows it and writes can refuse a wrong-typed element; today lists are untyped and only a heuristic could check. Raised by 1008. |
| 1012 | [Reasoning text as a workflow output](proposed/1012_reasoning_text_as_workflow_output.md) | Proposed | A `reasoning` output on LLM Call / Agent and optionally on On Flow End, instead of hosts reading the ledger's `result.reasoning`; open: which cycles, size/privacy, interface pin. |
| 1015 | [Memory blocs](proposed/1015_memory_blocs.md) | Proposed (5 operator decisions; 2 adversarial reviews) | Many named memory blocs (records with text, metadata, embeddings): hybrid search across chosen blocs, deterministic select, attach chosen blocs to an agent/LLM context (text within budget or KV prefix, generalising `prompt_cache_binding`), an agent tool bound to its blocs, nodes and console. Builds on AbstractCore file blocs + gateway `/blocs`. |
| 1016 | [Step state from the runtime](proposed/1016_step_state_from_the_runtime.md) | Proposed (2 adversarial reviews) | Clients group ledger records into steps themselves; an approved tool call's execution is a new step with the same idempotency key, so Flow and Observer showed it "waiting" forever (fixed client-side 2026-10-11). Options: one step id per effect, an explicit `resumes_step_id`, or 0993's shared replay. |
| 1017 | [AIRelays usage dialect](proposed/1017_airelays_usage_dialect.md) | Proposed | AIRelays answers `chat.completion` with Responses-API usage names (`input_tokens`/`output_tokens`); AbstractCore reads only `prompt_tokens`/`completion_tokens`, so every call records 0/0 with a correct total. Fix the relay, make AbstractCore read both (AbstractAssistant 0011 A), then drop Flow's raw-response fallback. |
| 0998 | [@-mentions of agents and entities from a session](proposed/0998_at_mentions_of_agents_and_entities_in_a_session.md) | Proposed (future) | Involve `@agent_1` / `@entity_1` from one session; participation recorded in the ledger; agora bridge vs gateway rooms; builds on 0212/0213/008 and the 0997 grant. |
| 0997 | [Referencing other sessions and their attachments, under user supervision](proposed/0997_cross_session_references_under_user_supervision.md) | Proposed (future) | "consult session @id and attachment @img1.jpg" with a visible, revocable grant in the ledger; until then a session sees only its own (gateway `artifact_not_in_session`). |
| 0996 | [Console and app UI follow-ups after the round-1 rework](proposed/0996_console_and_app_ui_follow_ups_after_the_round_1_rework.md) | Proposed | Entity blueprint phone layout, monitor-active-memory touch size republish, TUI sign-in status test, Observer landscape, console helper text re-measure, apps' https sentence. |
| 0995 | [Gateway-native TLS for remote browsers](proposed/0995_gateway_native_tls_for_remote_browsers.md) | Proposed | `tailscale serve` is the supported https path (no code from gateway 0.10.0); a second https listener only if a user can run neither Tailscale nor a reverse proxy. |
| 0976 | [Gateway rooted server URLs vs a standalone app's proxy](proposed/0976_gateway_rooted_server_urls_under_a_standalone_app.md) | Proposed (contract question) | `ledger_url`, `workspace_url`, `artifacts[].url` are rooted; fine under `/apps/`, bypass a standalone app's proxy. |
| 0931 | [Automations v3: connectors, calendar scheduling, summaries](proposed/0931_automations_v3_connectors_and_calendar_scheduling.md) | Proposed | File/email/build/journal sources as plugins; cron/tz; automatic summary turn; constrained fetching. |
| 0925 | [Retained reasoning loops Qwen3.8 MLX on long tool runs](proposed/0925_agent_reasoning_retention_loops_on_long_tool_runs.md) | Proposed (OPERATOR DECISION GATE) | ADR-0026 protects the unbounded reasoning retention in ReAct tool-call turns; at temperature 0.2 the model copies its own past reasoning and loops (run-3: 351k tokens, cancelled). Keep / scope / delegate to the template. |
| 0926 | [Writers of one run not serialized beyond resume](proposed/0926_run_writers_not_serialized_across_ticks_and_processes.md) | Proposed | Concurrent tick/cancel in-process and split-mode cross-process resumes need a store-level compare-and-set (review 32 (g)). |
| 0927 | [MTP drafter not in use on native runs](proposed/0927_mtp_drafter_not_in_use_on_native_runs.md) | Proposed (verify first) | `draft_model` False on every instrumented native run of the `-mtp` build; establish the end-to-end MTP request path and measure. |
| 0144 | [User profile metadata for selective model grounding](proposed/0144_user_profile_context_grounding.md) | Proposed | Discuss first/last name, birth date, inferred country, provenance, and query-time selective context injection before implementation. |
| 0151 | [Runtime Explorer contract](proposed/gateway-control-plane/0151_runtime_explorer_contract.md) | Proposed | Reviewer consensus: start with a read-only Gateway envelope contract and Observer page for typed runtime resources; defer `abstractexplorer`, delete/export, raw workspace browsing, and admin cross-user exploration. |
| 0152 | [AbstractManager package extraction](proposed/gateway-control-plane/0152_abstractmanager_package_extraction.md) | Proposed | Revisit a separate `abstractmanager` package only after console/config/workflow ACL surfaces prove real maintenance or reuse pressure. |
| 0155 | [Hosted proxy shared helper extraction](proposed/gateway-control-plane/0155_hosted_proxy_shared_helper_extraction.md) | Proposed | Keep conformance tests now; extract a shared Node helper only if Code/Observer or future hosted apps drift again. |
| 0162-0163 | [Installer and setup track](proposed/installers/README.md) | Proposed | Prepare signed installer CI and evaluate a CPU-local profile after the extraction, generated manifest, doctor, and install chooser work landed. |
| 0169 | [Gateway Console route-specific default catalogs](proposed/0169_gateway_console_route_specific_default_catalogs.md) | Proposed | Decide the smallest Defaults-modal adapter for embeddings, image/video, voice, and music catalog filtering without moving URL/key setup out of Providers. |
| 0181 | [Code node managed Python packages with simple authoring UX](proposed/0181_code_node_managed_python_packages_simplified_ux.md) | Proposed | Preserve the package-install architecture guardrails while making the user process simple: write imports, confirm package chips, prepare/test through Gateway, and run with Runtime/worker-managed provenance. |
| 0195-0196 | [Runtime artifact observability proposed track](proposed/runtime-artifact-observability/README.md) | Proposed | Parked follow-ups for wait handling via replayable session chat/handoff and first-class Session -> Turn -> Run hierarchy in Observer Runtime Activity. |
| 0206 | [Micro-model gating and hierarchical multimodal planning](proposed/0206_micro_model_gating_and_hierarchical_multimodal_planning.md) | Proposed | Preserve the idea of deterministic pre-gates plus cheap classifiers and richer coordinators, but defer it until the shared action/policy contract is real enough to support stable gating inputs. |
| 0208 | [AbstractCore lightweight capability surface boundary](proposed/0208_abstractcore_lightweight_capability_surface_boundary.md) | Proposed | Preserve the Gateway/Core entrypoint split by keeping Gateway actions durable/high-level and only promoting a narrower Core-side discovery contract if direct Core demand proves it is needed. |
| 0211 | [Public generate route override surface](proposed/0211_public_generate_route_override_surface.md) | Proposed | Keep structured temporary route overrides deferred until the internal resolved-route contract, topology parity, and Gateway policy ceilings are stable; if promoted later, prefer a separate advanced override surface over nesting route objects inside `request` or `output`. |
| 0230 | [Spatial memory: rooms and objects as entity recall anchors](proposed/0230_spatial_memory_rooms_for_entities.md) | Proposed | Maintainer proposal (team vote): give each summoned entity an inhabitable space it can populate with valued objects/texts/sounds; wandering/passing objects becomes a place/object recall channel (like the participants channel), fighting inward loops and giving human-like rootedness. Layer 1 = object-anchor graph channel (2D/no 3D); later layers use meshvault/abstract3d/abstractvision/abstractmusic. Non-goal: anchors never become authoritative memory or identity. |
| 0891 | [Flow: runtime-resolved handles as pins](proposed/0891_flow_runtime_resolved_handles_as_pins.md) | Proposed (pointer) | Root pointer to abstractflow `docs/backlog/proposed/0157`; 336 undrawable edges in 24 flows; "N hidden" badge is the interim. |
| 0892 | [Gateway tool deny list gaps; launch-folder trust for remote non-admins](proposed/0892_gateway_tool_deny_list_gaps_and_launch_folder_trust_for_non_admins.md) | Proposed (operator ruling needed) | Snapshot and schedule gaps closed 2026-09-26 (prefix rule, one guard `288f29f`); still open: shell not confined (0232), `.netrc`/`.docker`, trust default on for non-admins (REVIEW/09 B2). |
| 0893 | [Same-machine locality behind a reverse proxy](proposed/0893_same_machine_locality_behind_a_reverse_proxy.md) | Proposed | App-proxied requests are never local in trust-proxy mode; TUI treats a same-host LAN URL as remote until the first run; add a pre-run verdict route. |
| 0894 | [Migrate Flow and Code web proxies onto app-server](proposed/0894_migrate_flow_and_code_web_proxies_onto_app_server.md) | Proposed | Needs WebSocket proxying, pre-login token check, status shape in app-server; Flow vite dev proxy lacks the forwarding headers. Realises 0155's trigger. |
| 0895 | [MLX idle/TTL unload](deprecated/0895_mlx_idle_ttl_unload.md) | Deprecated 2026-11-03 (superseded by 1115) | The operator decided: idle unload is wanted; designed and planned as 1115. |
| 0896 | [Verify MTP drafter eject](proposed/0896_verify_mtp_drafter_eject_on_a_host_with_the_companion.md) | Proposed | Companion `mlx-community/Qwen3.8-27B-MTP-4bit` not cached on this host; eject with a loaded drafter unmeasured. |
| 0897 | [Standalone Local LLM clients register residency claims](proposed/0897_standalone_local_llm_clients_register_residency_claims.md) | Proposed | Only `MultiLocalAbstractCoreLLMClient` registers; another client's switch can eject a standalone client's model. |
| 0898 | [Token streaming: paths that still do not stream](proposed/0898_token_streaming_gaps_after_the_first_wave.md) | Proposed | Remote core, entity chat, entity own-time loop, `usage_unavailable` servers, raw-text servers with prompt-opened thinking; the ```json and MLX telemetry fixes are committed (status note 2026-09-26). |
| 0902 | [abstractskill pin history, wheel test, refresh pin](proposed/0902_abstractskill_bundle_pin_history_wheel_test_and_refresh_pin.md) | Proposed | Digest can change without a version bump; no wheel-content CI check; `entity-self-knowledge` pin stale. |
| 0903 | [Identity sync check in the release checklist](proposed/0903_identity_sync_check_in_the_release_checklist.md) | Proposed | `scripts/check_identity_sync.py` is monorepo-only and run by no CI; make it a recurrent release gate. |
| 0904 | [Refresh the "AUDIT ONLY" seat missions](proposed/0904_refresh_the_audit_only_seat_missions.md) | Proposed (operator decision gate) | Nine CLAUDE.md seat texts contradict the implementation work every agent was given. |
| 0905 | [AbstractCore public docstrings carry session history](proposed/0905_core_public_docstrings_carry_session_history.md) | Proposed | ~63 `help()`-visible docstrings still cite thread ids and "operator directive" wording (REVIEW/22 a′); mission names/dates already removed (`a0f0377`). |
| 0916 | [Flows dir setting; console TUI sign-in without env](proposed/0916_flows_dir_setting_and_console_tui_sign_in_without_env.md) | Proposed | `ABSTRACTGATEWAY_FLOWS_DIR` and the TUI's `ABSTRACTGATEWAY_AUTH_TOKEN` are still env-only; add a flag plus a stored setting. |
| 0917 | [Clear a saved trust-proxy switch](proposed/0917_gateway_trust_proxy_clear_saved_value.md) | Proposed | Once saved, nothing removes it; add `network set --trust-proxy default` / `trust_proxy: null`. |
| 0918 | [Tool calls left in a thinking block](completed/0918_agent_must_not_publish_reasoning_with_tool_markup_as_the_answer.md) | Proposed (operator ruling applied in core 2.16.0 `ffbd1e6`) | Clean calls execute; only unrunnable calls are surfaced; agent half open. |
| 0919 | [`analyze_code` crashes Python 3.9](proposed/0919_core_analyze_code_crashes_python39_on_unclosed_triple_quote.md) | Proposed | CPython 3.9 `ast.parse` segfault on a truncated unclosed `"""`; test skipped on 3.9 (`f1735a1`). |
| 0920 | [Identity card minute-match flake](proposed/0920_gateway_identity_card_flaky_minute_match.md) | Proposed | Dedup by clock minute; failed once on the 0.5.0 CI (3.13), green on rerun. |
| 0862 | [Gateway roles: admin, member (and maybe viewer), with admin-authorised choices](proposed/0862_gateway_roles_members_and_admin_authorised_choices.md) | Proposed (operator decisions pending: gate [0870](planned/0870_operator_rulings_for_gateway_roles_0862.md)) | Named roles and a gateway-wide provider/model allow/deny list that members choose within; clamp member `tool_policy` and workspace self-service; per-role route contract test; prompt for a daily-use member account when network mode leaves localhost (not at first run); member invite links. The two authorization defects it recorded (token-only session login; `PROTECT_READ=0` reads as admin) are fixed in gateway 0.4.1. |

## Runtime Artifact Observability Proposed Track

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0195 | [Observer wait handling via session replay and chat handoff](proposed/runtime-artifact-observability/0195_observer_wait_replay_chat_session_handoff.md) | Proposed | Investigate whether waiting runs should be answered through a replayable session/chat context rather than a narrow modal. |
| 0196 | [Observer session-turn-runtime hierarchy](proposed/runtime-artifact-observability/0196_observer_session_turn_runtime_hierarchy.md) | Proposed | Investigate a first-class Session -> Turn -> Run/Subrun -> Artifact/Log hierarchy for Runtime Activity and artifact/log navigation. |

## Installer And Setup Proposed Track

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0162 | [Signed installer CI and distribution](proposed/installers/0162_signed_installer_ci_and_distribution.md) | Proposed (macOS `.pkg` signing promoted as 0868; superseded by ADR-0038 for the bootstrap; still relevant to signed native apps only) | Move from prototype builds to signed/notarized native installer artifacts with checksums and rollback/support logs. |
| 0163 | [CPU local inference install profile](proposed/installers/0163_cpu_local_inference_install_profile.md) | Proposed | Evaluate `abstractframework[cpu]` separately from Light; require package-by-package backend and dependency evidence before promotion. |

## Multimodal Capabilities Completed Track

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0175 | [Multimodal capability taxonomy and schema](completed/multimodal-capabilities/0175_multimodal_capability_taxonomy_schema.md) | Completed | Added route-keyed `capability_routes`, JSON Schema validation, Core helper APIs, route-aware `/v1/models`, Runtime forwarding, Gateway Console route filters, and `input.music` default-route support; media-policy helper migration remains a follow-up. |

## Multimodal Capabilities Proposed Track

| ID | Item | Status | Notes |
|----|------|--------|-------|
| 0176 | [Multimodal model acquisition guidance](proposed/multimodal-capabilities/0176_multimodal_model_acquisition_guidance.md) | Proposed | Explore CLI/doctor and later console guidance for downloading/loading configured local models without conflating acquisition with defaults. |

## Release Trace

### Wave 0.12.0 (2026-11-02): RELEASED

Root abstractframework 0.12.0 pins abstractgateway 0.19.0, abstractcore 2.32.0, AbstractRuntime 0.16.0,
abstractagent 0.5.0, abstractassistant 0.17.0, abstractskill 0.3.4 and abstractvoice 0.19.5; npm flow 0.13.0,
code 0.14.0, observer 0.11.0, continuum 0.8.0, entity 0.10.0 (AbstractUIC v0.9.0: ui-kit 0.9.12, panel-chat 0.7.0);
crates abstractgateway-console 0.17.0, abstractcode 0.13.1, abstractcore-console 0.8.1, abstracttui 0.7.1 and the
new abstractavatar 0.1.0. Tags, commits and the registry check: [1113](completed/1113_release_wave_0_12_0_2026_11_02.md).
The root 0.12.1 wave: [1102](planned/1102_release_wave_2026_11_03_coordination.md).

### Wave 0.8.0 (2026-10-01): STAGED, not published

Branch `release-prep/2026-10-01` of every package (worktrees `untracked/release-r2/<repo>`). Root
abstractframework 0.8.0 pins abstractgateway 0.10.0, abstractcore 2.22.0, AbstractRuntime 0.8.2,
abstractassistant 0.11.0; crates abstractgateway-console 0.13.0, abstractcore-console 0.6.0; npm
code 0.9.0, flow 0.6.0, observer 0.5.0, continuum 0.6.0, entity 0.5.0; crate abstractcode 0.8.0.
Published by 2026-10-01 early morning: ui-kit 0.4.0, runtime 0.8.2, assistant 0.11.0, the five apps,
abstractcode 0.8.0; core 2.22.0 and gateway 0.10.0 (with their console crates) in progress. Closes the 0994 items marked Completed in 0.8.0 on publication.

Released on 2026-09-24 (two waves) and verified again on 2026-09-25 by the backlog trace (PyPI,
npm, crates.io APIs; GitHub releases). Record: [0867](completed/0867_release_waves_2026_09_24_and_coredoc_pass.md).

| Package | Version(s) | Tag → commit | Registry |
|---|---|---|---|
| abstractcore | 2.15.0, 2.15.1 | `v2.15.0` → `12528d3`, `v2.15.1` → `e91fe9b` | PyPI; GHCR `abstractcore-server:2.15.0` / `:2.15.1` |
| AbstractRuntime | 0.4.34 | `v0.4.34` → `a2e0e94` | PyPI (workflow_dispatch from `main`) |
| abstractgateway | 0.4.1, 0.4.2 (`v0.4.0` tag has no artifacts) | `v0.4.1` → `1075cde`, `v0.4.2` → `4b08b95` | PyPI; GHCR `abstractgateway:0.4.2` / `:latest` / `:0.4.2-gpu` |
| abstractgateway-console (crate) | 0.8.0 | — | crates.io (local token; 0857) |
| @abstractframework/ui-kit | 0.1.11 | `v0.1.11` → `ccd9184` | npm |
| @abstractframework/continuum | 0.3.0 | `v0.3.0` → `8e89b8c` | npm (CI, provenance) |
| @abstractframework/entity | 0.2.0 | `v0.2.0` → `d8ea226` | npm (CI, provenance) |
| abstractframework (root) | 0.3.0, 0.3.1 | `v0.3.0` → `0565c43`, `v0.3.1` → `cb29dda` | PyPI; GitHub releases with `AbstractFramework-Installer.pkg` (unsigned; 0868) |

Root 0.3.1 pins abstractcore 2.15.1, abstractgateway 0.4.2, AbstractRuntime 0.4.34. Docs pass
2026-09-25 (docs-only `main` commits): runtime `696f386`, core `194c312`, gateway `3312bfe`, root
`cfb4926`, continuum `7bc4616`, entity `f3b5a11`, uic `9a307b3`.

### Patch 0.6.2 (2026-09-28): STAGED

Cascade GO 2026-09-28: abstractcore 2.19.0 (staged on core `main`) -> abstractgateway 0.7.2 (staged on gateway
`main`, console crate 0.11.1) -> root 0.6.2 (`wave4/root`). Staging note `untracked/wave4-STAGE.md`; record
[0982](completed/0982_patch_0_6_2_one_upgrade_path.md). Root resolution passes once core 2.19.0 and gateway 0.7.2 are on PyPI.

### Wave 2 (2026-09-28, root 0.6.0): IN PROGRESS

Ledger `untracked/wave2/PLAN.md`; root staging note `untracked/wave2/stage-root.md`. Released: abstractvoice
`v0.13.0` → `1cdd727`; abstractcore `v2.18.0` → `238b693` (+ crate abstractcore-console 0.4.0, GHCR); AbstractRuntime
0.7.0 (`2f64a40`, dispatch) and 0.7.1 (`v0.7.1` → `ce4baa4`; image drop notice and image token estimate); abstractagent 0.3.17 (`98a96d7`, dispatch); AbstractUIC `v0.1.14` → `d12775f` (ui-kit 0.1.14,
panel-chat 0.1.19, app-server 0.1.11, monitor-gpu 0.1.10; monitor-memory 0.1.10 failed, 0952); abstractcode `v0.7.0` /
`web-v0.6.0` → `227e000`. Staged: abstractgateway 0.7.0 (`cbe2ef5`, console 0.11.0), AbstractUIC 0.1.15 (`45e9031`,
ui-kit only), flow 0.4.0, continuum 0.4.0, entity 0.3.0, observer 0.2.0 (`541fb1e`), assistant 0.9.0 (`e981344`), root
0.6.0 (`wave2/root`).

### 2026-09-27 wave (root 0.5.0): Automations v1

Released 2026-09-27 ~19:10–23:20 CEST (ledger `untracked/release-2026-09-27/PLAN.md`; checklist
[0941](completed/0941_automations_v1_release_wave_floors_bumps_and_root_pins.md)): vision 0.3.30, runtime 0.6.0, uic
v0.1.13, voice 0.12.0, flow 0.3.22, observer 0.1.14, assistant 0.8.0, core 2.17.0 (+ console crate 0.3.0), gateway 0.6.0
(`v0.6.0` → `6733b22`, console crate 0.10.0), root 0.5.0 (`v0.5.0` → `e455fa3`, `.pkg` from the tag).

### 2026-09-27 patch wave (root 0.4.1)

Released 2026-09-26 22:30 – 2026-09-27 00:55 CEST. Record [0932](completed/0932_release_patch_wave_2026_09_26.md); log
`untracked/release-2026-09-26/PATCH-RELEASE-LOG.md`. Tags: runtime `v0.5.1` → `8090efd`, core `v2.16.1` → `e333219`, agent `v0.3.15` → `6595453`,
gateway `v0.5.1` → `00d6c66`, assistant `v0.6.1` → `641b653`, root `v0.4.1` → `7decd36`.

### 2026-09-26 wave (root 0.4.0)

Released 2026-09-26 09:26–12:48 CEST with the operator's per-package go. Record:
[0921](completed/0921_release_wave_2026_09_26.md); ledger `untracked/release-2026-09-26/STATUS.md`;
log `untracked/missions-2026-09-25/RELEASE-LOG.md`.

| Package | Version | Tag → commit | Registry |
|---|---|---|---|
| abstractskill | 0.3.0 | `v0.3.0` → `efb1830` | PyPI; GH release |
| abstractcore | 2.16.0 | `v2.16.0` → `1190cf1` (fix-forwards `fa77136`, `f1735a1`, `ffbd1e6`, `1190cf1` on `5dbcb02`) | PyPI; GHCR `abstractcore-server:2.16.0`; GH release |
| AbstractRuntime | 0.5.0 | `v0.5.0` → `a1004cd` | PyPI (workflow_dispatch from `main`); GH release |
| abstractagent | 0.3.14 | `v0.3.14` → `db42e54` | PyPI; GH release |
| @abstractframework/ui-kit, panel-chat, app-server | 0.1.12, 0.1.17, 0.1.10 | `v0.1.12` → `f1b3e00` | npm (CI, provenance; app-server after the owner added its trusted publisher); GH release v0.1.12 |
| @abstractframework/flow | 0.3.21 | `v0.3.21` → `1543c43` | npm (CI, provenance); GH release |
| abstractcode (crate) / @abstractframework/code | 0.6.0 / 0.5.0 | `v0.6.0`, `web-v0.5.0` → `a636806` (relock `b243398`) | crates.io (trusted publishing) + 5 binaries; npm (CI, provenance) |
| @abstractframework/observer, entity, continuum | 0.1.13, 0.2.2, 0.3.2 | `v0.1.13` → `bf33805`, `v0.2.2` → `16de0a3`, `v0.3.2` → `c2530d1` (relocks) | npm (CI, provenance); GH releases for entity and continuum only |
| abstractassistant | 0.6.0 | `v0.6.0` → `4861218` | PyPI (workflow_dispatch); GH release |
| abstractgateway + abstractgateway-console (crate) | 0.5.0 + 0.9.0 | `v0.5.0` → `3f08db2` | PyPI; crates.io (trusted publishing, closes 0857); GHCR `:0.5.0` / `:latest` / `:0.5.0-gpu`; GH release |
| abstractframework (root) | 0.4.0 | `v0.4.0` → `3b9eb03` | PyPI (pins core 2.16.0, gateway 0.5.0, runtime 0.5.0, agent 0.3.14, skill 0.3.0, assistant 0.6.0); GH release with the unsigned `.pkg` (0868) |

The 2026-09-25 patch waves (root 0.3.2; core 2.15.2 / 2.15.3, runtime 0.4.35, gateway 0.4.3, entity
0.2.1, continuum 0.3.1) are in `untracked/release-2026-09-24/STATUS.md` but still have no backlog
record (see Hygiene Findings).

## Staged Patch Wave (2026-09-26, after root 0.4.0) — released 2026-09-27 (0932)

Kept as the staging history. Original text: local, unpushed, untagged release commits waiting for the operator's explicit per-release go (ledger
`untracked/release-2026-09-26/PATCH-STAGING.md`; reviews 29–34 under `untracked/missions-2026-09-25/REVIEW/`):
AbstractRuntime 0.5.1 `2100d1f` (0923) → abstractcore 2.16.1 `e333219` (0922) → abstractagent 0.3.15 `6595453` (0918: re-prompt
once on announced/unrunnable calls, `no_tool_call` stop, bounded nudge; crash fix for the 0.3.13/0.3.14 CodeAct/MemAct NameError) →
abstractgateway 0.5.1 `00d6c66` (floors runtime>=0.5.1 / core>=2.16.1 / agent>=0.3.15; quiet lost-race log) → abstractframework
0.4.1 `d08275b` (pins the four; image tags 0.5.1 / 2.16.1). Runtime and core are independent of each other; the gateway needs all
three on PyPI; root last. Open operator decision: 0925.

## Staged Release (2026-09-25/26 wave) — released 2026-09-26

Kept as the staging history; the wave shipped as recorded in 0921 (tags moved to the fix-forward and
relock commits named above). Original staging text: Plan: `untracked/missions-2026-09-25/STAGING.md`
(draft for the operator's personal check; no release without the operator's explicit per-release
go). Proposed order, each step's pins resolving on the previous ones: abstractskill 0.3.0 →
abstractcore 2.16.0 → AbstractRuntime 0.5.0 (workflow_dispatch from `main`) → abstractagent 0.3.14 →
ui-kit 0.1.12 / app-server 0.1.10 / panel-chat 0.1.17 (FINAL tarball sha256 `1e84bbf7…`,
`6586583f…`, `a6411d52…`) → abstractgateway 0.5.0 + console crate → flow 0.3.21 → abstractcode
crate 0.6.0 / web 0.5.0 (after the 0899 relock) → observer / entity / continuum patches →
abstractassistant 0.6.0 → abstractframework 0.4.0. Pre-release steps: 0890, 0899,
`scripts/check_identity_sync.py`, the floors named in STAGING, a yank decision for abstractcore
2.15.3, and rewriting the local unpushed release commits (runtime 0.4.36, gateway 0.4.4, root 0.3.3)
to the proposed versions. Completed records: 0906–0915 (below).

## Recent Completed Work

| ID | Item | Completed | Notes |
|----|------|-----------|-------|
| 1180 | [An activated skill is always reachable; the core and gateway skills ship by default](completed/1180_an_activated_skill_is_always_reachable_and_the_core_and_gateway_skills_ship_by_default.md) | 2026-11-10 | Original path `planned/1180_…`; created 2026-11-08. Built on main, unreleased: runtime `b22c901` + security allowlist `08ebf18`, gateway `134b90a4`, abstractskill `bf6b982` (0.3.11). Tests red-without (7 / 3 / 5), skill seeding tests, forged-variable probe refused; live since the 2026-11-08/09 restarts. Residual: the self-knowledge skill never mentions `idle`. |
| 1178 | [Stopping personal time leaves the entity awake and visitable](completed/1178_stopping_personal_time_leaves_the_entity_awake_and_visitable.md) | 2026-11-10 | Original path `proposed/1178_…` (never planned); created 2026-11-08. Runtime `3cafac9` under phase contract v3 / spec v22–v25 (personal off ends awake); 9 of 10 new tests red before. The operator's decision on the item's gate was never recorded; his phase rulings superseded it. |
| 1162 | [MCP `initialize` sends `{}` capabilities; strict servers accept it](completed/1162_mcp_initialize_sends_null_capabilities_strict_servers_refuse.md) | 2026-11-10 | Original path `planned/1162_…`; created 2026-11-08. AbstractCore `44897db3`, pushed, ships in 2.35.0; `tests/test_mcp_handshake.py`; verified live against Context7 (core session). |
| 1146 | [Understanding pass: every memory's title and summary authored with it](completed/1146_understanding_pass_summaries_always_computed.md) | 2026-11-10 | Original path `planned/1146_…`; created 2026-11-07. Closed for the authored title-and-summary part: memory `c4ffc45`…`f310865` + `8235daf`, runtime `4eefddb`…`432f178` + `baa401f`, `b6d50d3`, gateway `a749e4e5`, `58b51667`, `5c2f5db7`; three Codex reviews, live G re-check PASS. Drain, ripple, extraction stay in 1171–1173; private entries in 1186. |
| 1145 | [Every entity activity is durable in the runtime (steps 1–2)](completed/1145_entity_activity_is_durable_in_the_runtime.md) | 2026-11-10 | Original path `planned/1145_…`; created 2026-11-07. Runtime `d217d93` (tool results whole as home artifacts), gateway `d1d9656f` (artifact routes); tests red-without; live since 2026-11-08 13:30. Steps 3–4 → planned 1188. |
| 1184 | [A visit never fails on a busy entity](completed/1184_a_visit_never_fails_on_a_busy_entity.md) | 2026-11-09 (**operator review pending**) | Filed directly as completed (no planned path); created 2026-11-09. Aletheia's visits were cancelled after 55 s while a personal tick ran. Fix: no time limit anywhere between the click and the open visit (gateway doors, lease waits, app client calls), the own-time loop starts no new work once a visitor knocks; the 60 min idle close is the only timeout. AbstractRuntime `4978eda`, AbstractGateway `81a92233`, AbstractEntity `e07f930` (local, not pushed); app deployed locally as r39b; gateway restart pending. Tests red-without + mutants; one adversarial reviewer, three passes. 2026-11-10: the operator tested the live stack on 2026-11-09 evening (visits waited, hand-over worked); the review flag stays until he says so. |
| 1181 | [One-time understanding backfill on theforge](completed/1181_one_time_understanding_backfill_on_theforge.md) | 2026-11-08 | Original planned path: `untracked/understanding-pass-2026-11-07/drafts/abstractframework/1137_one_time_understanding_backfill_on_theforge.md` (never filed; root 1137 is another item); final path `completed/1181_…`; created 2026-11-07. 2,176 texts (hypnos 53, castor 454, ephemeral 1,409, nerin 260) through memory's verbs; verify ok in every home (usage unchanged, integrity ok) except one ephemeral recall probe; 4 concurrent best; backups under `untracked/understanding-backfill/backups/`. |
| 1115 | [Idle unload of loaded models: 60 min by default, a kept-loaded model never unloads](completed/1115_model_idle_unload_default_60_min_lock_never.md) | 2026-11-07 | Shipped in AbstractCore 2.34.0, AbstractRuntime 0.18.0 and AbstractGateway 0.20.0; real-weights e2e (unload, kept-loaded persistence across restart). Follow-up: the `vmmap` back-to-baseline sample. |
| 1103 | [A gateway pause or restart never fails a run](completed/1103_gateway_pause_or_restart_never_fails_a_run.md) | 2026-11-07 | Shipped in AbstractRuntime 0.17.0 (#33) and AbstractGateway 0.20.0 (#98); e2e red before, green after; approved on real weights. The `EffectInterrupted` question stays with decision 1117. |
| 1132 | [Final stable AbstractFramework release](completed/1132_final_stable_release.md) | 2026-11-06 | AbstractSkill 0.3.10 and root 0.13.0 only; pins the published component matrix; PyPI release run 42305102886. |
| 1131 | [Pull before edits, branches and PRs](completed/1131_pull_before_edits_branches_and_prs.md) | 2026-11-05 | Moved from planned; pull-first workspace and release instructions. Build/start gates removed after operator clarification; optional source audits retained. Local implementation; publication held. |
| 1113 | [Release wave 0.12.0 (2026-11-02)](completed/1113_release_wave_0_12_0_2026_11_02.md) | 2026-11-02 | Created 2026-11-03 as the release record of root 0.12.0: matrix, tags → commits, registry check (PyPI, npm, crates.io). |
| 1109 | [The installer never leaves a gateway running outside systemd](completed/1109_installer_never_leaves_an_unsupervised_gateway.md) | 2026-10-29 | Renumbered 2026-11-03 from 1072 (duplicate id; 1072 is the proposed core recommendation bands). Shipped in root 0.12.0. |
| 1093 | [1093 — Question state and durable clarification deadlines](completed/accumulated-evidence/1093_question_state_and_durable_clarification_deadlines.md) | 2026-11-01 | Created 2026-10-31; moved through authorized planned/ from proposed/. Source, real-model and browser/native validation; [delivery receipt](evidence/1088/delivery.md). Physical/KV validation stays separate. |
| 1092 | [1092 — Reply to brèves during active work](completed/accumulated-evidence/1092_reply_to_breves_during_active_work.md) | 2026-11-01 | Created 2026-10-31; moved through authorized planned/ from proposed/. Source, real-model and browser/native validation; [delivery receipt](evidence/1088/delivery.md). Physical/KV validation stays separate. |
| 1082 | [Contextual selection and explicit Code steering](completed/1082_contextual_content_selection_and_agent_steering.md) | 2026-10-31 | Created 2026-10-31; moved from `planned/1082_contextual_content_selection_and_agent_steering.md`. UTF-8 source geometry, click/drag/table/code highlight, responsive keyboard actions, preserved draft and explicit normal Send. Full local TUI/Code checks and independent review pass; unreleased. [Evidence](evidence/1082/README.md). |
| 1081 | [Avatar rendering fidelity and platform quality](completed/1081_avatar_rendering_fidelity_and_platform_quality.md) | 2026-10-31 | Created 2026-10-31; moved from `planned/1081_avatar_rendering_fidelity_and_platform_quality.md`. Five Watch reference procedures, shared RGBA materials, quality tiers, cached terminal raster; native/Wasm/browser/Qt evidence and independent approval. All 569 Apple files unchanged; unreleased. [Evidence](evidence/1081/README.md). |
| 1055 | [Release wave 2026-10-27: voice library, replay, memory graph, UI primitives](completed/1055_release_wave_2026_10_27_voice_library_replay_memory.md) | 2026-10-28 | Moved from `planned/`. Root 0.11.15 pins abstractcore 2.31.0, AbstractRuntime 0.15.0, abstractagent 0.4.0, abstractgateway 0.17.0, AbstractMemory 0.4.0 (one-way vector/graph migration), abstractvoice 0.19.2, abstractassistant 0.15.0, abstractskill 0.3.3; npm Code 0.12.0, Observer 0.9.0, Entity 0.8.0, Continuum 0.7.1. Open: `@abstractframework/note` 0.2.0 npm publish failed; Flow 0.11.0 and the abstractcode 0.11.0 crate unreleased. |
| 1037 | [iPhone rich sharing with original files](completed/1037_iphone_rich_conversation_sharing_with_original_files.md) | 2026-10-18 | Moved from `planned/1037_iphone_rich_conversation_sharing_with_original_files.md`; created/completed 2026-10-18. Mint New, rich ordered transcript and original artifacts/recorded writes, owned cleanup and context guards. 235 package + five native + one physical export test passed; screenshot/adversary approved. Normal 0.6.18 (26) installed/launched. Actual Mail/Notes destination rendering unverified; uncommitted. [Evidence](evidence/1037/README.md). |
| 1036 | [iPhone three-island navigation and conversation sharing](completed/1036_iphone_three_island_navigation_and_conversation_share.md) | 2026-10-18 | Moved from `planned/1036_iphone_three_island_navigation_and_conversation_share.md`; created/completed 2026-10-18. Conversations / Share-Files-Tools / Settings islands, responder below, New preserves responder; explicit loaded-text export. 230 package + three native tests passed, screenshots/adversary approved. Guard yielded to Watch; normal 0.6.17 (25) installed/launched; uncommitted. [Evidence](evidence/1036/README.md). |
| 1035 | [iPhone cycle graph and separate tool call details](completed/1035_iphone_cycle_graph_and_tool_call_details.md) | 2026-10-18 | Moved from `planned/1035_iphone_cycle_graph_and_tool_call_details.md`; created/completed 2026-10-18. Separate per-agent cycle graph and searchable calls with input/output; amber approvals/lavender tools. 228 package + three native tests passed, physical saved history 12 cycles/four calls/four approvals, zero issues; adversary approved. Normal 0.6.16 (24) installed/launched; uncommitted. [Evidence](evidence/1035/README.md). |
| 1034 | [iPhone direct toolbar and reliable activity counts](completed/1034_iphone_direct_toolbar_and_reliable_activity_counts.md) | 2026-10-18 | Moved from `planned/1034_iphone_direct_toolbar_and_reliable_activity_counts.md`; created/completed 2026-10-18. Direct Files/New/gear, bounded long title, store-owned coalesced loads and positive-only counters. 223 package tests, native visual checks, nine physical saved answers with zero issues; adversary approved. Normal 0.6.15 (23) installed/launched; uncommitted. [Evidence](evidence/1034/README.md). |
| 1033 | [Hamlet voice routing and chat isolation](completed/1033_hamlet_voice_route_and_chat_isolation.md) | 2026-10-18 | Moved from `planned/1033_hamlet_voice_route_and_chat_isolation.md`; created/completed 2026-10-18. Exact incident traced; router history leak reproduced/fixed, immutable .15 uploaded. 17+6 source and 41 HTTP tests; real 8 MB WAV decoded on iPhone, regular start uses corrected account selection. Uncommitted. [Evidence](evidence/1033/README.md). |
| 1032 | [iPhone timed expandable activity](completed/1032_iphone_timed_expandable_activity.md) | 2026-10-18 | Moved from `planned/1032_iphone_timed_expandable_activity.md`; created/completed 2026-10-18. Public model/routing/media outputs, usage, start/end/elapsed, chronological child/root history and resolved wait timing. 218 package tests, native visual/regression and physical proof; adversary approved. Normal 0.6.14 (22) installed/launched, uncommitted. [Evidence](evidence/1032/README.md). |
| 1031 | [iPhone condensed file and web activity](completed/1031_iphone_condensed_file_and_web_activity.md) | 2026-10-18 | Moved from `planned/1031_iphone_condensed_file_and_web_activity.md`; created/completed 2026-10-18. Positive-only mail/file/web counters and source details, workspace handoff. 211 package tests, six native scenarios across corrected rerun, one physical proof; adversary approved. Actual changed file/sent email recognized. Normal 0.6.13 (21) installed/launched; uncommitted. [Evidence](evidence/1031/README.md). |
| 1030 | [iPhone read and sent email collections](completed/1030_iphone_read_and_sent_email_collections.md) | 2026-10-18 | Moved from `planned/1030_iphone_read_and_sent_email_collections.md`; created/completed 2026-10-18. Directional read/sent counts; compact searchable multi-message lists and individual details. 201 package + 4 native UI + 1 physical history check passed. Demo verifies 3 reads/3 sends; actual saved history 0 reads/1 send. Normal iPhone 0.6.12 (20) installed/launched. Uncommitted; [evidence](evidence/1030/README.md). |
| 1029 | [iPhone sent-email receipts](completed/1029_iphone_sent_email_receipts.md) | 2026-10-18 | Moved from `planned/1029_iphone_sent_email_receipts.md`; created/completed 2026-10-18. Envelope count and per-answer send/reply receipts. 195 package tests, 3 native UI checks plus final receipt recheck, 1 physical read-only replay passed. Actual existing send has complete fields; no test emails sent. iPhone 0.6.11 (19) installed/launched. Uncommitted; [evidence](evidence/1029/README.md). |
| 1108 | [Compact iPhone answer actions and browse session files](completed/1108_iphone_compact_answer_actions_and_session_file_browser.md) | 2026-10-18 | Moved from `planned/1028_iphone_compact_answer_actions_and_session_file_browser.md`; created/completed 2026-10-18. Compact answer actions, workspace hierarchy/Markdown previews, audio toggle. 185 package + 17 native + 1 physical test passed; actual 769-byte summary retrieved, 20 conversation-audio artifacts hidden. Normal iPhone 0.6.10 (18) installed/launched. Uncommitted; [evidence](evidence/1108/README.md). Renumbered 2026-11-03 from 1028 (duplicate id). |
| 1010 | [Loop Limit node](completed/1010_loop_limit_node.md) | 2026-10-11 | Moved from `planned/`. A circle (↺3) on the path that repeats: `again` at most `max` times, then `limit reached`; `count` is the pass number. Counts per iteration of the enclosing loop, else per run. Operator decisions recorded. Uncommitted. |
| 1008 | [Add to List Variable node](completed/1008_add_to_list_variable_node.md) | 2026-10-11 | Moved from `planned/`. `item` adds one element, `items` each element, in one step; null adds nothing. Also fixed: Set Variables wrote the previous step's output keys as variables. Uncommitted. |
| 0982 | [Patch 0.6.2: one upgrade path](completed/0982_patch_0_6_2_one_upgrade_path.md) | 2026-09-28 | Root record of 0.6.2 (staged on `wave4/root`): the line, the `.command`, and Update in the consoles and tray run one installer; remembered options, release matrix, restart everywhere; `--no-start` keeps the recorded port; pins core 2.19.0, gateway 0.7.2, console 0.11.1. |
| 0983 | [Follow-ups after root 0.6.2](planned/0983_follow_ups_after_0_6_2.md) | Planned | GitHub API rate limit of the update check, core's stored image route on 8 GB Macs (done in core 2.19.0), hand-started gateway on the recorded port without `--no-start`, pwsh coverage, update log length. |
| 0869 | [Apple text tier boundaries vs the fit budget](completed/0869_apple_text_tier_boundaries_vs_the_fit_budget.md) | 2026-09-28 | Moved from `planned/`. Operator ruling: tiers unchanged (9B below 24 GiB, 27B 24–128, Flash-Next 128+); abstractcore 2.19.0 aligns the fit estimate with the 24 GB measurement (sysctl 20480 on 24 GB, 114688 on 128 GB, printed, never run); root 0.6.2 pins it. |
| 0980 | [Patch 0.6.1: commands on PATH, terminal sign-in, shared Run now hint](completed/0980_patch_0_6_1_commands_on_path_tui_sign_in_run_now_hints.md) | 2026-09-28 | Root record of the patch wave (staged on `wave3/root`): fix/installer-clis + fix/run-now-hint merged, pins gateway 0.7.1, assistant 0.9.1, code 0.7.1 / web 0.6.1, observer 0.2.1. |
| 0981 | [Follow-ups after root 0.6.1](planned/0981_follow_ups_after_0_6_1.md) | Planned | Gate findings (gateway, AbstractCode, kit accessibility), docs contradicting code, small product bugs from the site screenshots, release-process gaps. |
| 0984 | [Console TUIs: Left/Right switch the global tab](completed/0984_console_tuis_left_right_arrows_switch_global_tab.md) | 2026-09-29 | Moved from `planned/`. abstractgateway-console 0.11.1 (gateway 0.7.2) and abstractcore-console 0.4.1 (core 2.19.0); a focused vertical scroll pane still keeps the arrows (0985). |
| 0985 | [AbstractTUI: vertical scroll pane releases Left/Right](planned/0985_abstracttui_vertical_scroll_pane_releases_left_right.md) | Planned | Follow-up of 0984: a vertical-only scroll pane should leave Left/Right to the global screen switch. |
| 0986 | [Input/output modality parity: voice and music input](planned/0986_input_output_modality_parity_voice_music.md) | Planned | Outputs split voice/music/vision/3D; input has one generic "audio" kind. |
| 0963 | [Kit pointer reader: FIFO-safe open](completed/0963_kit_gateway_pointer_reader_fifo_safe_open.md) | 2026-09-28 | Moved from `planned/`. app-server 0.1.12 (AbstractUIC v0.1.15, on npm); the TUI, console and Assistant readers are FIFO-safe too. |
| 0943 | [Local gateway pointer file for non-Python clients](completed/0943_local_gateway_pointer_file_for_non_python_clients.md) | 2026-09-28 | Moved from `planned/`. Kit v0.1.14 and AbstractCode 0.7.0 released; gateway 0.7.0, assistant 0.9.0, apps and root 0.6.0 publish in wave 2. |
| 0946 | [Qwen3-ASR broken on Transformers 5.x](completed/0946_qwen3_asr_broken_on_transformers_5.md) | 2026-09-28 | Moved from `planned/`. Released in abstractvoice 0.13.0. |
| 0947 | [128 GiB tier fit vs the GPU wired limit](completed/0947_large_mac_tier_fit_and_gpu_wired_limit.md) | 2026-09-28 | Moved from `planned/`. `needs_gpu_limit` in abstractcore 2.18.0; console rendering in gateway 0.7.0. |
| 0948 | [Wan2.2 A14B 8-bit on 64–95 GiB Macs](completed/0948_wan_a14b_video_on_64gb_macs.md) | 2026-09-28 | Moved from `planned/`. Measured resident ~72 GiB in abstractcore 2.18.0; recommendation unchanged by measurement. |
| 0949 | [Core local-model tests out of date and invisible to CI](completed/0949_core_local_model_tests_out_of_date_and_uncovered_by_ci.md) | 2026-09-28 | Moved from `planned/`. CI `local-models` job, required by release; abstractcore 2.18.0. |
| 0950 | [Qwen3-TTS sampler choice as launch flags](completed/0950_qwen3_tts_sampler_choice_as_launch_flags.md) | 2026-09-28 | Moved from `planned/`. Released in abstractvoice 0.13.0. |
| 0930 | [Automations: AbstractCode and console surfaces](completed/0930_automations_code_and_console_surfaces.md) | 2026-09-28 | Moved from `planned/`. AbstractCode half released (0.7.0 / web 0.6.0); console half → 0971. |
| 0941 | [Automations v1 release wave](completed/0941_automations_v1_release_wave_floors_bumps_and_root_pins.md) | 2026-09-27 | Moved from `planned/` on 2026-09-28. Released with root 0.5.0 (`v0.5.0` → `e455fa3`). |
| 0890 | [Wire bundled-flow interface pins, then rebuild the gateway bundles](completed/0890_wire_bundled_flow_interface_pins_and_rebuild_gateway_bundles.md) | 2026-09-28 | Moved from `planned/`. Ships in abstractflow 0.4.0 (`3ad9dbc` + docs `561f4bd`, publishing in wave 2): entity-chat/goodbye `success`/`meta`, multiagent-coding `passed`, `KNOWN_GAPS` removed, deep-research scripts on 0.1.8. No gateway rebuild needed. |
| 0928 | [Automations v1: runtime-native scheduled/triggered tasks](completed/0928_automations_v1_runtime_native_scheduled_and_triggered_tasks.md) | 2026-09-27 | Moved from `planned/`. Released 2026-09-27 with root 0.5.0 (0941). Runtime `79d9bf6`…`d02578a` (2957/26), gateway `57f26b9`…`4ece2f5` (2514, acceptance 16/16; review 55 pending), uic `9da01a0`…`1eb6d82`, flow `c5961d1`…`0d4bf76`, observer `56af9b4`…`9685fe0`, assistant `e3a0445`…`52d75df`; reviews 41–54 GO after fixes; E2E 9/9 with the real model; decisions D1 (tool approval, typed waits), session ids, turn roots, notify convention. Follow-ups 0937–0941. |
| 0936 | [Release trace: 2026-09-27 wave (agent 0.3.16, assistant 0.7.0, root 0.4.2)](completed/0936_release_wave_2026_09_27.md) | 2026-09-27 | Heuristic removed from the agent; gateway-first Assistant sessions; first installer with the fixed uninstaller. |
| 0934 | [Uninstall purge races the gateway and misses user data](completed/0934_uninstall_purge_races_the_gateway_and_misses_user_data.md) | 2026-09-27 | Moved from `planned/`. Process tree stopped first; verified purge of every user-data location; data-dir guards; live on main (dee84f9, 737a9cb, 33df8f7). |
| 0932 | [Release trace: patch wave 2026-09-26/27 (root 0.4.1)](completed/0932_release_patch_wave_2026_09_26.md) | 2026-09-27 | runtime 0.5.1, core 2.16.1, agent 0.3.15, gateway 0.5.1, assistant 0.6.1, root 0.4.1; 24/24 matrix; real install; installer on the GH release. |
| 0923 | [A wait resumed twice runs the Agent node's child twice](completed/0923_runtime_resume_of_the_same_wait_must_run_once.md) | 2026-09-27 | Moved from `planned/`. Runtime per-run resume lock + typed `StaleResumeError`; gateway lost-race handling. Shipped in 0.5.1/0.5.1. |
| 0922 | [MLX prompts follow the model's chat template](completed/0922_mlx_prompts_follow_the_models_chat_template.md) | 2026-09-27 | Moved from `planned/`. Chat-template renderer on every MLX lane; iteration-3 calls 0/5 → 3/3. Shipped in core 2.16.1. |
| 0918 | [Agent must not publish reasoning with tool markup as the answer](completed/0918_agent_must_not_publish_reasoning_with_tool_markup_as_the_answer.md) | 2026-09-27 | Moved from `proposed/`. Re-prompt once, `no_tool_call` stop, crash fix. Shipped in agent 0.3.15. |
| 0924 | [Verified: sampling reaches the sampler on every MLX lane](completed/0924_native_mtp_lane_sampling_verified.md) | 2026-09-26 | Verification record: temperature/top_p/top_k/seed applied on mlx-lm, native and native-batching lanes; identity table; no fix. |
| 0921 | [Release wave 2026-09-26 (root 0.4.0)](completed/0921_release_wave_2026_09_26.md) | 2026-09-26 | 17 packages from 13 repos, per-package go; fix-forwards core `fa77136`/`f1735a1`/`ffbd1e6`/`1190cf1`, code `a636806`; relocks; 24/24 matrix + real scratch install; follow-ups 0918–0920. |
| 0899 | [npm relock and kit floors after the kit publishes](completed/0899_npm_relock_and_kit_floors_after_the_kit_publishes.md) | 2026-09-26 | Moved from `planned/`. Relocks code `b243398`, observer `bf33805`, entity `16de0a3`, continuum `c2530d1`, tagged; published packs = local clean packs. |
| 0857 | [crates.io trusted publishing for the console crates](completed/0857_crates_io_trusted_publishing_for_console_crates.md) | 2026-09-26 | Moved from `planned/`. `abstractgateway-console` 0.9.0 published by CI trusted publishing (run 36234261343); runbook text still missing. |
| 0915 | [Adversarial review programme of the 2026-09-25/26 wave](completed/0915_adversarial_review_programme_of_the_2026_09_25_wave.md) | 2026-09-26 | 23 reviews (REVIEW/00–22) + E2E 23/23; the defects that mattered (gateway secrets served, proxied browsers counted local, argv hand-over, shelf corruption, locked models ejected, latency root cause, reverted fixes, silent edge loss). |
| 0914 | [Token streaming end to end](completed/0914_token_streaming_end_to_end.md) | 2026-09-26 | `llm.delta`/`llm.delta_end` on the run stream from runtime to panel-chat, Code web/TUI and Assistant; MLX telemetry parity; thinking-stream root cause (first delta 5.75 s → 0.49 s). Released 2026-09-26 (0921). |
| 0913 | [Clean model eject across backends and the default-switch leak](completed/0913_clean_model_eject_across_backends_and_default_switch_leak.md) | 2026-09-26 | MLX/HF/GGUF/embeddings eject, switch ejects before the new default loads, lock-aware ejects, memory basis in console/tray; M1 17.6 GB → 3 MB. Released 2026-09-26 (0921). |
| 0912 | [Code TUI: MTP in `/model`, `/files`, `/about`, gateway default, help](completed/0912_code_tui_mtp_in_model_files_about_gateway_default_help.md) | 2026-09-26 | TUI 763 → 815 tests; truthful `--help` defaults. Released 2026-09-26 (0921). |
| 0911 | [Assistant: hand-over, overlap fix, window defaults, workflow selector, raw-HTML fix](completed/0911_assistant_handover_overlap_window_defaults_workflow_selector_raw_html.md) | 2026-09-26 | 0600 hand-over file, transcript cross-write fixed, 650/28 defaults, raw HTML off. Closes 0875. Released 2026-09-26 (0921). |
| 0910 | [Conversation workspace browse/preview, one guard, built-in deny](completed/0910_conversation_workspace_browse_preview_one_guard_and_builtin_deny.md) | 2026-09-26 | Files in Code web and TUI; data folder never served; one guard on every run start (`288f29f`). Released 2026-09-26 (0921). |
| 0909 | [Default agent workflow](completed/0909_default_agent_workflow_gateway_setting_and_clients.md) | 2026-09-26 | `agents.default_workflow.<interface>`, `@default` resolved on the server, three doors, no client fallback. Released 2026-09-26 (0921). |
| 0908 | [Framework identity, About screens, forwarded-address rule](completed/0908_framework_identity_about_screens_and_proxy_forwarded_address.md) | 2026-09-26 | One descriptor, About in every app, `gatewayVersionRows`; proxies overwrite `X-Forwarded-For` + app-proxy marker. Released 2026-09-26 (0921). |
| 0907 | [Skills shipped with abstractskill, seeded by the gateway](completed/0907_skills_shipped_with_abstractskill_and_seeded_by_the_gateway.md) | 2026-09-26 | abstractskill 0.3.0 `seed_registry` (locked, never overwrites operator edits); gateway seeds at start. Released 2026-09-26 (0921). |
| 0906 | [Flow interface pins, edge preservation, deep-research wiring](completed/0906_flow_interface_pins_edge_preservation_and_deep_research_wiring.md) | 2026-09-26 | Load→save lost 336 edges in 24 flows, now 0; deep-research reads `prompt`. Released 2026-09-26 (0921). |
| 0900 | [Chat-turn latency regression in switch-v3](completed/0900_chat_turn_latency_regression_in_switch_v3.md) | 2026-09-26 | Moved from `proposed/`. Root cause gateway `0ccbe73` (data folder enumerated into the system prompt); fixed as deny prefixes; E2E prompt byte-identical, 2,989 tokens. |
| 0875 | [Assistant one-time sign-in handover](completed/0875_assistant_one_time_sign_in_handover.md) | 2026-09-26 | Moved from `planned/app-surfaces/`. Desktop hand-over file + loopback-only redeem; record 0911. Released 2026-09-26 (0921). |
| 0867 | [Release waves of 2026-09-24 and the 2026-09-25 docs pass](completed/0867_release_waves_2026_09_24_and_coredoc_pass.md) | 2026-09-25 | Trace of root 0.3.0 and patch 0.3.1 (versions, tags, registries, incidents) plus the coredoc commits; follow-ups 0868–0888. |
| 0866 | [Test isolation in abstractcore and abstractgateway](completed/0866_test_isolation_in_abstractcore_and_abstractgateway.md) | 2026-09-24 | HOME/HF_HOME per test, socket + subprocess guards, `network`/`real_home` markers; full suites leave the real home untouched. Slice of 0849. |
| 0865 | [Core catalog tiers, MTP companions and offline-first loading](completed/0865_core_catalog_tiers_companions_and_offline_first_loading.md) | 2026-09-24 | abstractcore 2.15.0/2.15.1: Apple memory tiers, companion downloads, `models verify`, no process-wide HF offline writes, cancel attribution. |
| 0864 | [Gateway engines, apps, tray and network settings](completed/0864_gateway_engines_apps_tray_and_network_settings.md) | 2026-09-24 | abstractgateway 0.4.1/0.4.2: engines without a terminal, gateway-managed apps with signed-in open, Network setting, tray control centre, settings instead of env vars. |
| 0863 | [First-run console and one-action Mac installer](completed/0863_first_run_console_and_one_action_mac_installer.md) | 2026-09-24 | Root 0.3.0/0.3.1: `.pkg` + `.command` + uninstaller, full-page setup guide; fresh install 76 s to a signed-in console. |
| 0233 | [Real run cancellation: abort in-flight LLM calls](completed/0233_real_run_cancellation_abort_in_flight_llm_calls.md) | 2026-09-23 | Closed by the 2026-09-25 trace (was still planned): core 2.13.41 `cancel_event`, runtime 0.4.32 cancel reaches the effect, gateway 0.2.30 kill switch; decode stops within one token. |
| 0855 | [One-line install, first-run console and model/engine management](completed/0855_one_line_install_and_model_management_wave.md) | 2026-09-23 | Root 0.2.0: uv-based `install.sh`/`install.ps1` defaulting to gateway 0.3.0 (service + claim link), doctor probes, manifest v2, `CRATE_RELEASE_VERSIONS`, 30-package inventory with `abstractcore-console`, docs; pins core 2.14.0, runtime 0.4.33, gateway 0.3.0. |
| 0198 | [Observer observability replay workbench](completed/runtime-artifact-observability/0198_observer_observability_replay_workbench.md) | 2026-06-06 | Added bounded artifact summaries and indexed session-turn discovery to Runtime history bundles, plus an Observe Replay tab and monitor-only Runtime Activity actions. |
| 0199 | [AbstractFlow and AbstractAssistant vision LoRA and batch surface](completed/0199_abstractflow_and_abstractassistant_vision_lora_and_batch_surface.md) | 2026-06-14 | Flow now surfaces task-filtered provider/model discovery, `count`, ordered `seeds`, and stacked LoRA adapters in the media node authoring UI, while Assistant forwards the same route fields and adapter discovery through its Gateway thin-client path. |
| 0197 | [Runtime artifact type OR filters and stable facets](completed/runtime-artifact-observability/0197_runtime_artifact_type_or_filter_facets.md) | 2026-06-06 | Type chips now compose as OR, keep available counts visible from base facets, and Gateway regression coverage verifies mixed-kind artifact filters return a union. |
| 0194 | [Observer runtime activity monitor and wait actions](completed/runtime-artifact-observability/0194_observer_runtime_activity_monitor_and_wait_actions.md) | 2026-06-06 | Runtime Activity now separates operational supervision from artifact browsing with attention queues, readable waiting context, safe actions, honest loaded-page counts, and offline/focus/responsive fixes. |
| 0193 | [Runtime artifact coredoc and explore skill](completed/runtime-artifact-observability/0193_runtime_artifact_coredoc_and_explore_skill.md) | 2026-06-06 | Added cross-package artifact/retrieval docs, regenerated LLM docs, and validated the `runtime-explore` skill. |
| 0190 | [Media generation provenance and enrichment](completed/runtime-artifact-observability/0190_media_generation_provenance_and_enrichment.md) | 2026-06-06 | Added Runtime-owned descriptor payload helper, generated-media descriptors/metadata, Gateway projection preservation, STT descriptors, link sanitization, and media provenance tests. |
| 0192 | [Observer canonical artifact explorer UI](completed/runtime-artifact-observability/0192_observer_canonical_artifact_explorer_ui.md) | 2026-06-06 | Observer now uses Gateway-backed artifact envelopes/stats/pages, separates semantic media kinds from render formats, and exposes preview/provenance/action detail with focused tests/build/browser smoke validation. |
| 0191 | [Gateway artifact envelope, query, and provider traces](completed/runtime-artifact-observability/0191_gateway_artifact_envelope_query_and_provider_traces.md) | 2026-06-06 | Gateway now projects Runtime artifact descriptors into `artifact_envelope_v1`, exact stats/facets, bounded pages, access-action stats, and canonical/legacy-safe filters. |
| 0189 | [Runtime artifact catalog and access stats](completed/runtime-artifact-observability/0189_runtime_artifact_catalog_and_access_stats.md) | 2026-06-06 | Runtime artifact metadata now persists descriptors/access stats and supports exact counts, facets, filters, paging, and repairable file-store catalogs. |
| 0188 | [Artifact descriptor contract and ADR](completed/runtime-artifact-observability/0188_artifact_descriptor_contract_and_adr.md) | 2026-06-06 | Added ADR-0036 and the Runtime-owned artifact descriptor contract separating render kind, semantic kind, provenance, media facts, and legacy fallback labels. |
| 0187 | [Framework PDF profile pins](completed/0187_framework_pdf_profile_pins.md) | 2026-06-06 | Root Light, Apple, and GPU pins now consume Core/Runtime/Gateway versions with permissive PDF read/write support and regenerated installer manifest coverage. |
| 0180 | [AbstractFlow compact node pin disclosure](completed/0180_abstractflow_compact_node_pin_disclosure.md) | 2026-06-04 | Added a generic UI-only node pin disclosure policy, compact bottom chevron, focused Vitest coverage, lint/build validation, and browser QA for compact/expanded/connected optional pins. |
| 0178 | [Gateway and Flow reasoning control propagation](completed/0178_gateway_flow_reasoning_control.md) | 2026-06-03 | Added Gateway run-scoped `thinking`, Flow LLM/Agent controls and pins, Runtime VisualFlow propagation, AbstractAgent generation-param forwarding, docs, and focused Gateway/Runtime/Agent/Flow validation. |
| 0177 | [Flow route-aware provider and model selection](completed/0177_flow_route_aware_model_selection.md) | 2026-06-03 | Threaded Core/Gateway `capability_route` discovery into Flow selectors and Runtime Provider Models execution, including fail-closed invalid route handling, docs, and focused Runtime/Flow validation. |
| 0175 | [Multimodal capability taxonomy and schema](completed/multimodal-capabilities/0175_multimodal_capability_taxonomy_schema.md) | 2026-06-03 | Added route-keyed model capability metadata and schema, Core route helpers, `/v1/models?capability_route=...`, Runtime/Gateway forwarding, Gateway Console route filters, docs, and focused cross-package tests. |
| 0174 | [Audio understanding model registry coverage](completed/0174_audio_understanding_model_registry.md) | 2026-06-02 | Added source-backed Core registry entries and route hints for Qwen3-Omni Captioner/Instruct, Qwen2.5-Omni, Qwen2-Audio, Audio Flamingo 3, and MOSS-Audio; Qwen3.6 remains audio false; Qwen3.6 MTP GGUF variants no longer overclaim image/video; schema, alias, lookup, and duplicate-key checks passed. |
| 0173 | [Core provider endpoint profiles](completed/0173_core_provider_endpoint_profiles.md) | 2026-06-02 | Added Core-owned single-principal provider endpoint profiles, `abstractcore config set-provider/providers/models/test-provider/delete-provider`, `endpoint:*` registry/factory and embedding-manager resolution, OVH-style docs, and redacted CLI output. |
| 0172 | [Explicit multimodal default fallback routing](completed/0172_explicit_multimodal_default_fallback_routing.md) | 2026-06-02 | Made `input.voice` and explicit/covered `input.video` the fallback gates, removed Flow default editing from Model Residency, allowed blank LLM/Agent pins to use Gateway defaults, added Auto provider switch-back options, and validated Core/Gateway/Runtime/Flow behavior. |
| 0171 | [Gateway Console sandbox client grounding and media attachments](completed/0171_gateway_console_sandbox_client_grounding_and_media.md) | 2026-06-01 | Added browser-local prompt grounding for Console Sandbox text tests, fixed artifact-backed image uploads through Gateway/Runtime/Core into native OpenAI-compatible `image_url` payloads, and documented the prompt-only untrusted metadata boundary. |
| 0170 | [Core and Gateway capability-default config convergence](completed/0170_core_gateway_capability_defaults_config_convergence.md) | 2026-06-01 | Added scoped Core config files and `abstractcore config` defaults commands; Gateway baseline/user defaults now write runtime-scoped Core config only. |
| 0165 | [AbstractFlow web-only product migration](completed/0165_abstractflow_web_only_product_migration.md) | 2026-05-31 | Flattened AbstractFlow into the root npm web package, removed Python package/backend/tests, moved examples to `examples/flows`, removed Python Flow from root pip profiles, and updated launch/docs/release paths. |
| 0161 | [Three-path public install guide](completed/0161_three_path_public_install_guide.md) | 2026-05-31 | Added `docs/install.md`, linked it from user docs, and clarified that Light is remote-first rather than reduced-functionality. |
| 0160 | [Framework doctor and manifest CLI](completed/0160_framework_doctor_and_launch_cli.md) | 2026-05-31 | Added the `abstractframework` console script with `doctor` and `manifest` commands; launch remains deferred unless it can delegate cleanly. |
| 0159 | [Generated install manifest contract](completed/0159_generated_install_manifest_contract.md) | 2026-05-31 | Added manifest generator, checked-in JSON/schema, CLI drift check, and tests tying the manifest to root pins. |
| 0158 | [Installer repository extraction](completed/0158_installer_repository_extraction.md) | 2026-05-31 | Moved installer prototypes to `https://github.com/lpalbou/AbstractInstallers` and removed the tracked root `abstractinstallers/` tree. |
| 0157 | [Gateway provider endpoint profiles](completed/0157_gateway_provider_endpoint_profiles.md) | 2026-05-31 | Added Gateway-owned provider endpoint profiles with descriptions, write-only API keys, virtual `endpoint:*` providers in discovery, Runtime resolution, local dynamic provider construction, console UI with model discovery, and tests. |
| 0156 | [Retained runtime admin lifecycle](completed/0156_retained_runtime_admin_lifecycle.md) | 2026-05-30 | Added admin-only retained runtime list/transfer/purge routes, Gateway Console actions, scoped purge deletion, transfer semantics, and regression tests. |
| 0154 | [Multi-user security release blockers](completed/0154_multi_user_security_release_blockers.md) | 2026-05-30 | Added retained-runtime reservations, Code/Observer hosted URL guards, published launcher user bootstrap, and `.DS_Store` cleanup. |
| 0149 | [Cross-app Gateway auth and defaults convergence](completed/0149_cross_app_gateway_auth_defaults_convergence.md) | 2026-05-30 | Per-app hosted/local auth/default matrix completed; Flow, Code Web, and Observer use hosted browser-session proxy auth; shared auth/default component intentionally deferred until duplication creates real pressure. |
| 0141 | [Flow browser-session Gateway auth](completed/0141_flow_browser_session_gateway_auth.md) | 2026-05-30 | Initial Flow browser sign-in removed server/admin ambient browser auth; 0153 now supersedes raw token cookies with opaque Gateway browser sessions. |
| 0140 | [Abstract Release Skill](completed/0140_abstract_release_skill.md) | 2026-05-24 | Added a read-only framework release orchestration skill with package discovery, release-wave planning, dependency-floor review, root profile pin drift checks, PyPI visibility gates, and approval/traceability guidance. |
| 0139 | [Unified Framework Capability Defaults](completed/0139_unified_framework_capability_defaults.md) | 2026-05-24 | Core-owned routing defaults for input/output/embedding/rerank, Gateway control-plane access, atomic provider/model resolution, catalog-backed Flow defaults UI, and qwen3.6 text default. |

## Hygiene Findings

Scan of 2026-09-25 (details and fix plan in [0889](planned/0889_normalize_the_legacy_root_backlog.md)):

- 24 filenames exist in both `planned/` and `completed/` (035, 036, 041, 042, 043, 102–120): the
  planned copies are stale.
- 231 item files lack a four-digit `NNNN_` prefix (three-digit legacy names, hub-era
  `NNN-<package>-…` names, `2026-05-08_*` date prefixes in `proposed/` and `completed/`).
- Reused IDs, e.g. `001`–`018` (legacy and hub-era), `0212`–`0214` (`planned/agency-parity/` and
  `proposed/`). 2026-11-03: the four-digit reuses are resolved: the proposed `0212`–`0214` became
  1110–1112, completed `1028` (iPhone actions) became 1108 and completed `1072` (installer) became 1109;
  the three-digit legacy reuses remain with 0889.
- `planned/agency-parity/` holds items marked "Done (tested)" without completion moves.
- `scripts/gen_llms_full.py` inlines this overview and ~30 backlog items into the root
  `llms-full.txt`, which therefore goes stale on every backlog edit (0883); it was not regenerated
  by this trace (docs outside `docs/backlog/` are out of its scope).
- ADR candidates flagged, not written: "no environment-variable instructions in user-facing text;
  every setting has web, terminal and CLI doors" (applied across gateway 0.4.1, see 0864).

Scan of 2026-09-26 (after 0906–0915):

- Every file created or moved on 2026-09-26 (0890–0915, 0875, 0900) has a unique four-digit `NNNN_`
  prefix and no date; no four-digit ID is reused; no new file appears in two lifecycle folders. The
  legacy violations above are unchanged (0889).
- Backlog behind the code: the 2026-09-25 patch wave (root `v0.3.2` / local 0.3.3, abstractcore
  `v2.15.2` / `v2.15.3`, AbstractRuntime `v0.4.35`, gateway 0.4.3 images) has no release record, and
  planned items look fixed by it without being closed: 0874 (core `cb2c160`, in `v2.15.2`), 0872 and
  0888 (runtime `fc2a27d`, in `v0.4.35`; the constant is now 2.15.3), 0884 (gateway `c197b86`
  `exclude_docs: backlog/`, on `main`, not yet deployed). Verify against the registries and close
  them in the next release trace; not closed here (outside this wave).

Scan of 2026-09-26 (after the release, 0921):

- 0921 has a unique four-digit prefix; 0857 and 0899 moved with `git mv`, and every link to their
  old `planned/` paths (overview, 0908, 0914, 0915) now points at `completed/`. Counts recounted on
  disk. The 2026-09-25 patch-wave gap above is unchanged.

## Planning Notes

- 2026-11-11 00:45: operator decisions: 1199 REJECTED (`@agent` stays; pointer left in proposed/, text in deprecated/); 1185 Q1 fixed now (zero-turn visit forms no memory, runtime 0.19.4), Q2-Q4 next release; 1203 deferred; 1186 guardian = the creating account.
- 2026-11-10 23:20: proposed [1205](proposed/1205_owner_can_close_a_memory_from_the_app.md) (website user review: no retract button; gateway close route + app action).
- 2026-11-10 22:10: planned [1204](planned/1204_ledger_rows_show_tools_and_files_per_step.md) (gateway step_tools marker + core file_effect fact; Entity 0035).
- 2026-11-10 19:55: proposed [1202](proposed/1202_watchdog_kill_under_machine_starvation.md) (two watchdog kills at load 292; self-healed by the supervisor; load-aware grace).
- 2026-11-10 18:30: planned [1201](planned/1201_topic_versions_churn_at_every_self_elected_rest.md) (64 topic versions in a day on a live home: runtime trigger + memory incremental versions, next wave).
- 2026-11-10 17:50: proposed [1200](proposed/1200_a_flow_powers_the_entitys_cognition.md) (blueprint page out, Flow-powered cognition later; operator's idea).
- 2026-11-10 ~11:50: proposed [1199](proposed/1199_rename_the_reserved_agent_chip.md) (rename `@agent`, candidate `@ai`; operator open to it, deferred: five repos pin the slug).
- 2026-11-10 (credits 10 %, handoff, pass 2): planned [1198](planned/1198_communities_follow_ups_after_the_first_three_nights.md); 1179 publish log refreshed with the handoff table; 1187 absorbs the two 0.21.0 mentions known limits; 1197 state recorded.
- 2026-11-10 (credits 10 %, handoff): planned [1195](planned/1195_load_performance_code_web_and_entity_settings.md), [1196](planned/1196_live_activity_panel_actionable_realtime_feedback.md), [1197](planned/1197_self_knowledge_brief_in_the_entity_prefix.md). Counts +3 planned. Entity-app UI findings of the operator's test filed in abstractentity's backlog by the Entity session.

- 2026-11-10: planned [1194](planned/1194_night_authoring_budget_as_a_mind_setting.md) (sleep.authoring_budget in the cognition profile; next wave). Counts +1 planned.

- 2026-11-10: planned [1193](planned/1193_stop_fence_gateway_residuals_after_the_fourth_review.md) (the four gateway Stop windows that ship as known limits in 0.21.0). Counts +1 planned.

- 2026-11-10: planned [1192](planned/1192_local_gate_python_m_pip_inside_a_job_created_venv_and_the_cargo_publish_text_skip.md) (two local-gate defects found in the wave). Counts +1 planned.

- 2026-11-10: backlog hygiene pass after the 2026-11-08/09 build days (evidence: `untracked/release-2026-11-07/RESUME.md`,
  `audit-fable/PACKAGES.md` sections c and e, `ROADMAP-2026-11-09-2010.md`; every commit checked against its repo's log).
  Commit `9300ceb`: [1180](completed/1180_an_activated_skill_is_always_reachable_and_the_core_and_gateway_skills_ship_by_default.md),
  [1145](completed/1145_entity_activity_is_durable_in_the_runtime.md) (steps 1–2; steps 3–4 → new planned
  [1188](planned/1188_the_entity_probes_its_own_runtime_and_personal_ticks_are_real_runtime_runs.md)),
  [1146](completed/1146_understanding_pass_summaries_always_computed.md) (authored titles and summaries; rulings kept) and
  [1162](completed/1162_mcp_initialize_sends_null_capabilities_strict_servers_refuse.md) moved from planned to completed with
  completion reports; [1168](planned/1168_an_unreachable_model_endpoint_parks_the_step_and_the_run_continues_when_it_is_back.md)
  stays planned with a built / not-built ledger (the prober was already split out as proposed 1169 and the operator's
  14:40 revision names 1168 as the next release's decision wait: one id per feature); 1171 notes the tracked
  `drain_authoring`. Commit `2066365`: [1178](completed/1178_stopping_personal_time_leaves_the_entity_awake_and_visitable.md)
  moved from proposed to completed (runtime `3cafac9`; the operator's decision on its gate was never recorded, his
  phase rulings superseded it); 1184 gains the operator's live test of 2026-11-09 evening (review flag kept). Commit
  `3fc88b4`: [1179](planned/1179_release_wave_understanding_pass.md) "Refresh 2026-11-10" (earlier sections kept).
  Commit `6e603b3`: new planned [1189](planned/1189_inline_mentions_in_the_composer_text_with_badges_and_per_entity_segments.md),
  [1190](planned/1190_the_memory_graph_shows_whole_life_access_counts_served_by_the_gateway.md),
  [1191](planned/1191_shipped_agent_bundles_bake_20_iterations_and_subworkflows_drop_the_ceiling.md); the guardian's
  life-cycle rights appended to [1175](proposed/1175_may_visit_permission_for_entities.md); voice backlog 0069 referenced
  from 1179. Counts recounted (planned 207/163, proposed 119/116, completed 317/134). Not moved by this root pass,
  because their files live in package repos: gateway 1166 session kinds (built: `514d6175`, `e089fc05`, `2a68b105`;
  `abstractgateway/docs/backlog/planned/`) and Code 1163 reconnect (built: kit `d67570f` `c197daf` `ca5720d` `2a230fe`
  `2e6738e`, Code `8aca634` `94b5ae1` `3ffa584` `2a5c432`; `abstractcode/docs/backlog/planned/`; one 400 px residual) —
  their owners close them. 1185, 1186 and 1187 unchanged.

- 2026-11-09: planned [1187](planned/1187_a_mention_becomes_a_job_by_the_entitys_own_judgment.md) (operator agreed the design: mention = question by default; the entity takes it as a job with a tool; report-back into the conversation; badge override; Entity app job button). Counts +1 planned.

- 2026-11-09: proposed [1186](proposed/1186_private_means_private_from_others_not_from_the_owner.md)
  (operator: privacy holds against other entities and users, not the owner; rediscuss before any build). Counts +1 proposed.

- 2026-11-09: proposed [1185](proposed/1185_every_interaction_forms_a_memory_and_sleep_may_fold_or_prune_the_empty_ones.md)
  from the operator's ruling that every interaction forms a memory; the fold/prune half is a decision gate. Counts +1 proposed.

- 2026-11-09: filed [1184](completed/1184_a_visit_never_fails_on_a_busy_entity.md) as completed and flagged for
  operator review (operator: "write everything you have done in a backlog item (completed) but flagging it for
  review"). Counts +1 completed. Fixed drift in the counts row: the backfill record is 1181, not 1180. Related open
  items: 1178 (stop → awake and visitable) and the phase contract's `entity_asleep` refusal (see 1184 follow-ups).

- 2026-11-09: Added office3d project rooms (1182 planned) and specialty workflows (1183 proposed); current theme work is separate. Counts updated for these two files.

- 2026-11-08 ~15:00: operator ruling "pause all dev and create backlog items for them". Filed the understanding-pass
  track (planned 1171, 1179; proposed 1172, 1173; READMEs in both folders), the mentions slice 1174 (planned) with
  proposed 1175/1176, hygiene 1177/1178 (proposed, decision gates), and the completed backfill record 1180 (drafted as
  1137; that id was taken). Dated notes appended to 1150, 1152, 1146, 1138 (slice table), 0998, 1110, 1111, 1112.
  The release order relayed with the pause ("runtime → memory") was corrected to memory → runtime in 1179 (runtime requires
  AbstractMemory). New files 1171–1179 first landed inside another seat's commit `e3cc72f` (a sweep of the working
  tree); content unchanged, completed by this pass's commit. Recount in Current Counts (with the
  `accumulated-evidence` drift fix).

- 2026-11-04: ADR 0052 (digital identity, Proposed) and 1119 (planned) / 1120 (proposed) filed from the architect's
  drafts `untracked/release-2026-11-03/identity/` (content kept, format only). Recount in Current Counts.

- 2026-11-03: 1115 filed (planned, next wave) from the operator's idle-unload rulings and the architect report
  `untracked/release-2026-11-03/architect-model-ttl.md` (option C). 0895 moved to `deprecated/` (superseded), 1076
  question 2 marked answered, 0991's slice table links 1115. Recount: planned 198/154, proposed 82/79, deprecated 3/3.

- 2026-11-03: backlog repair (release audit R9). Duplicate four-digit ids renumbered, the later item of each
  pair moving: completed 1028 (iPhone actions, added 2026-10-21; 1028 approval emails added 2026-10-19) → 1108
  with its evidence folder; completed 1072 (installer, committed after 1072 core bands) → 1109; proposed
  0212–0214 (entity handles, @mention, federation; created 2026-07-08, after the agency-parity items of
  2026-07-07) → 1110–1112. Links fixed in 0994, 0998, 1029, 1031, the overview and the root CHANGELOG; stale relative links
  left by earlier moves fixed in 1032, 1038, 1040 and 1044 (0942's link to `completed/0853_…` has no target in
  this repository and stays as is). New:
  1113 (0.12.0 release record), 1114 (split from 1098). 1099 stays planned, release pending. Recount in
  Current Counts.

- 2026-10-31: completed 1081/1082 after rendering/selection test matrices and independent approval;
  preserved original planned paths and completion reports, updated coredoc/agent skills/indexes,
  retained native/browser/Qt evidence and interaction guide. Recount: planned 186, proposed 76,
  completed 294, deprecated 2, recurrent 3. Intake IDs 1081–1086 are unique. Follow-up triage:
  planned 1083 activity/sleep/long-uptime contract; proposed 1084 expression/persona, 1085 terminal
  image ownership, 1086 custom source geometry; existing 1079 publication/floors. No release or
  Apple edits. Older legacy naming/duplicate defects remain in 0889.

- 2026-10-18: created 1028 before code changes for the iPhone compact actions and session file-browser repair; planned count 176 → 177. (Renumbered 1108 on 2026-11-03: 1028 was also the approval emails item.)

- 2026-10-18: added retrospective item 1027 after the operator identified a missing backlog
  trace for already-committed Runtime/orchestrator/iPhone work. Kept it planned because the
  remote image repair is not deployed/verified. Copied temporary evidence into the repository,
  recorded test limits and mixed-workspace failures, reconciled current file counts, and
  checked that 1027 is unused across all lifecycle/topic folders. Legacy numbering defects
  are unchanged and remain tracked by 0889.

- 2026-09-25 post-release trace: closed 0233 (shipped 2026-09-23, never moved); recorded 0863–0867
  for the 2026-09-24 waves; created 0868–0889 (two topic tracks: app-surfaces, docs-hygiene);
  refreshed 0849, 0850, 0855, 0856, 0857, 0858, 0859, 0860, 0861, 0862, 0162 with dated status
  notes; added `recurrent/` with the two minimum process tasks. Counts above replaced the previous
  qualitative placeholders.

- 2026-09-26 follow-up triage of the 2026-09-25/26 mission wave (`untracked/missions-2026-09-25/`:
  PLAN, CONTRACTS, S-DESIGN, track reports, REVIEW/00–15): created 0890–0904 (two planned release
  steps, thirteen proposed). 0894 realises the trigger of 0155 (three copies of the proxy forwarding
  rules); fold 0155 into 0894 when promoting. REVIEW/16 (latency bisect) had not landed; fold it into
  0900. The wave's own completion record is written at release time, not here.

- 2026-09-26 (second pass, after the wave): completed records 0906–0915 written for the ten tracks
  of the 2026-09-25/26 mission wave; 0875 (planned/app-surfaces) and 0900 (proposed) moved to
  `completed/`; status notes appended to 0892 and 0898; counts recounted on disk (0905 included).
  **The release is staged and waits for the operator's go** (Staged Release section); 0890 and 0899
  stay planned as its release steps.

- 2026-09-26 (third pass): **released**. Release trace 0921 written; 0857 and 0899 completed;
  0890 annotated (half done, stays planned); proposed rows added for 0916–0920; release follow-ups
  rewritten. Local stacks: rerun `./scripts/start-local.sh --build`.

- 2026-09-27 (Automations v1 backlog pass): 0928 moved to `completed/` with its completion report (built, reviewed, E2E
  passed, UNRELEASED). New planned 0937–0941 cover the accepted follow-ups and the release wave. 0929, 0930 and 0931
  are unchanged (the next phases). Package records are completed in runtime (0847), gateway (0928), abstractuic (0029),
  flow (0158), observer (0002) and assistant (0852). abstractagent 0034 and abstractcode 0001 stay planned with notes.
  Counts recounted on disk: planned 120 → 124, completed 244 → 245.

- 2026-10-31: completed 1087 (created/completed 2026-10-31), moved `proposed/1087_cross_device_session_read_receipts.md` to `completed/1087_cross_device_session_read_receipts.md`. Durable account reads, shared web/native clients and fitted previews verified; native device rollout and registry release remain separate.

## Operating Notes

- Use `docs/adr/` for durable architecture policy.
- Use this backlog for execution traceability, validation evidence, and follow-up state.
- New backlog item filenames should use `NNNN_<slug>.md`; date-prefixed legacy files should not be copied for new work.
- Run the [recurrent passes](recurrent/README.md) after every release wave; the `abstract-release`
  process expects a backlog trace (release record in `completed/`, follow-ups as items).

- 2026-11-01: authorized 1088/1089/1092–1095; completed 1092/1093 after source, real-model, browser/native checks and independent adversary. Four planned validation items remain; 1090/1091 proposals unchanged. Counts planned 190/proposed 78/completed 297.

## Active release

- 2026-11-10: [1179](planned/1179_release_wave_understanding_pass.md) is in preparation (refresh 2026-11-10): candidates
  Core `8b970550` (first, alone) and Voice `2b98d1e` wait for the operator's go; memory waits for the Stop fence; the
  gateway's fence half is pending (no gateway restart until it lands).
- Paused (2026-11-08): the next wave is [1179](planned/1179_release_wave_understanding_pass.md), planned and paused;
  root main carries 0.13.1 with no `v0.13.1` tag.
- Last published: root 0.13.0, released on 2026-11-06 ([1132](completed/1132_final_stable_release.md)).
