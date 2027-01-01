# Abstract Framework - Architectural Decision Records (ADRs)

This directory contains centralized ADRs for the entire Abstract Framework ecosystem:
- **AbstractCore** - LLM abstraction and provider routing
- **AbstractRuntime** - Durable workflow execution
- **AbstractAgent** - Agent patterns (ReAct, CodeAct)
- **AbstractGateway** - Protected runtime control plane and thin-client API
- **AbstractFlow** - Visual authoring + workflow orchestration
- **AbstractSemantics** - Standalone semantics registry for predicates/types/schema refs
- **AbstractMemory** - Optional temporal KG memory store
- **AbstractCode** - Host UX (CLI/REPL) for running workflows
- **AbstractVoice / AbstractVision / AbstractMusic** - Optional modality capability plugins

## Why Centralized ADRs?

The Abstract Framework is a multi-package ecosystem where architectural decisions often span multiple packages. Centralizing ADRs:
- Prevents duplicate/conflicting decisions across packages
- Shows the full picture of framework architecture
- Makes cross-cutting concerns visible
- Simplifies onboarding for new contributors

## ADR Index

### Framework-Wide Decisions

| ID | Title | Status | Date | Packages | Summary |
|----|-------|--------|------|----------|---------|
| 0001 | [Layered Architecture](0001-layered-architecture.md) | Accepted | 2025-12-14 | All | Core + Runtime → Agent → Flow (refined by ADR-0032) |
| 0002 | [Effect System Design](0002-effect-system-design.md) | Accepted | 2025-12-14 | Runtime, Agent | Effects as first-class side-effect requests |
| 0003 | [Tool System Architecture](0003-tool-system-architecture.md) | Accepted | 2025-12-14 | Core, Runtime, Agent | Single decorator, session-level registry, passthrough |
| 0004 | [Observability Strategy](0004-observability-strategy.md) | Accepted | 2025-12-14 | All | Unified events, fingerprint channels, agent communication |
| 0005 | [Memory Architecture](0005-memory-architecture.md) | Proposed | 2025-12-14 | Core, Runtime, Agent, Memory | ArtifactStore now; long-term memory as separate package |
| 0006 | [Durable Tool Execution (Toolsets & Executors)](0006-durable-tool-execution.md) | Accepted | 2025-12-15 | Core, Runtime, Agent | Persist tool specs only; execute via host-configured executors |
| 0007 | [Active Context vs Stored Memory (Provenance)](0007-active-context-and-memory-provenance.md) | Accepted | 2025-12-17 | Runtime, Agent, Code, Memory | Active context is a view; archived spans stored with provenance |
| 0008 | [Token Terminology and Parameter Naming](0008-token-terminology.md) | Accepted | 2025-12-17 | Core, Runtime, Agent, Code | Clarifies max_tokens vs max_output_tokens semantics |
| 0009 | [Connected Memory Recall (Provenance-First, Graph-Ready)](0009-connected-memory-recall-and-provenance.md) | Accepted | 2025-12-18 | Runtime, Agent, Code, Memory | Runtime-owned recall by span/time/tags; connected recall contracts |
| 0010 | [Runtime-Owned Node Traces (Scratchpad/Trace)](0010-runtime-owned-node-traces.md) | Accepted | 2025-12-21 | Runtime, Agent, Flow, Code | Durable per-node traces under run.vars["_runtime"]["node_traces"] |
| 0011 | [Runtime Ledger Subscriptions + AbstractCore Event Bridge](0011-ledger-subscriptions-and-event-bridge.md) | Accepted | 2025-12-21 | Runtime, Core, Flow, Code | Subscribe to StepRecord appends; optional GlobalEventBus bridge |
| 0012 | [Portable WorkflowArtifact (Serializable)](0012-portable-workflowartifact.md) | Deprecated | 2026-01-08 | Runtime, Flow, Code | Deprecated to avoid dual semantics engines; prefer VisualFlow bundles + runtime compiler |
| 0013 | [Durable Run Controls (Pause/Resume/Cancel)](0013-durable-run-controls-pause-resume-cancel.md) | Accepted | 2025-12-26 | Runtime, Flow | Runtime-owned pause/resume/cancel via vars["_runtime"]["control"] |
| 0014 | [Runtime-Authoritative Timeouts (LLM + Tool Execution)](0014-runtime-authority-timeouts.md) | Proposed | 2025-12-31 | Runtime, Core, Flow | Runtime defines LLM/tool timeouts and propagates them to AbstractCore (local + server) |
| 0015 | [Execution Targets + Remote Tool Workers (MCP-first)](0015-execution-targets-and-remote-tool-workers.md) | Proposed | 2026-01-02 | Runtime, Core, Flow, Code | Placement + discovery + MCP-first remote tool execution |
| 0016 | [Tool Calling Pipeline and Responsibility Boundaries](0016-tool-calling-pipeline-and-responsibility-boundaries.md) | Proposed | 2026-01-04 | Core, Runtime, Agent, Code, Flow, Memory | Codifies outbound/inbound tool pipelines and ownership boundaries |
| 0017 | [Host UI Events and Durable Prompts](0017-host-ui-events-and-durable-prompts.md) | Proposed | 2026-01-07 | Runtime, Flow, Code | Reserved host UX events + durable ask/wait prompting |
| 0018 | [Durable Run Gateway and Remote Host Control Plane (Commands + Ledger Replay)](0018-durable-run-gateway-and-remote-host-control-plane.md) | Accepted | 2026-01-08 | Runtime, Flow, Code | Remote control plane: durable commands + ledger replay; thin-client friendly |
| 0019 | [Testing Strategy and Levels (Basic → Intermediate → Full)](0019-testing-strategy-and-levels.md) | Accepted | 2026-01-07 | All | Test taxonomy and expectations for durability/portability |
| 0020 | [Agent Host Pool and Orchestrator Placement (Run-Pinned Hosts)](0020-agent-host-pool-and-orchestrator-placement.md) | Accepted | 2026-01-08 | Runtime, Flow, Code | Pin each run to one orchestrator host; host pool is discovery+routing; no mid-run migration |
| 0021 | [Deployment Topologies and Supported Scenarios](0021-deployment-topologies-and-supported-scenarios.md) | Accepted | 2026-01-08 | Runtime, Gateway, Flow, Code, Core | What works today vs what needs more work (thin clients, remote tools, gateway) |
| 0022 | [Orchestrator Host Model (Runtime Kernel vs Gateway Service)](0022-orchestrator-host-and-runtime-daemonization.md) | Proposed | 2026-01-16 | Runtime, Gateway, Flow, Code, Observer | Clarifies “who runs” the kernel; recommends API/runner separation vs runtime daemon |
| 0023 | [File Attachment Path Resolution and Authorization (Absolute Paths + Mounts)](0023-file-attachment-path-resolution-and-authorization.md) | Proposed | 2026-01-19 | Code | Allow `@/abs/path` only under workspace/mount roots; canonicalize to virtual paths; blacklist wins |
| 0024 | [Attachment Placeholders + Compaction Invariants (No Duplicate File Content)](0024-attachment-placeholders-and-compaction-invariants.md) | Proposed | 2026-01-19 | Runtime, Core, Gateway, Code, Observer | Store once; inject metadata-only placeholders; bounded `open_attachment`; compaction preserves placeholders |
| 0025 | [KG Entity Normalization (Stable CURIEs) and De-duplication Strategy](0025-kg-entity-normalization-and-dedup.md) | Proposed | 2026-01-20 | Memory, Runtime, Flow | Stable `ex:` instance IDs + deterministic normalization; sets a pragmatic path toward de-dup |
| 0026 | [Truncation Policy and Contract (CRITICAL)](0026-truncation-policy-and-contract.md) | Accepted | 2026-01-25 | All | Forbid silent truncation; warn+tag truncation; fail loudly on critical paths |
| 0027 | [Timeout Policy and Contract (CRITICAL)](0027-timeout-policy-and-contract.md) | Accepted | 2026-01-26 | All | Forbid silent timeouts; conservative defaults; warn+tag timeouts |
| 0028 | [Capabilities Plugins + Library/Framework Modes (Audio/Voice/Vision/Music)](0028-capabilities-plugins-and-library-framework-modes.md) | Accepted | 2026-02-04 | Core, Runtime, Gateway, Code, Voice, Vision, Music | Clarifies usage modes + plugin-first multimodal integration |
| 0029 | [Permissive Dependency and Licensing Policy](0029-permissive-dependency-and-licensing-policy.md) | Proposed | 2026-01-31 | All | Keep dependencies permissive and minimal by default |
| 0030 | [Security test fixtures and isolation (no real sensitive paths)](0030-security-test-fixtures-and-isolation.md) | Proposed | 2026-02-02 | Gateway, Runtime | Avoid real OS-sensitive paths in tests; prevent repo-state leakage |
| 0031 | [Workflow LLM routing overrides (`provider`/`model` first, `base_url` advanced)](0031-workflow-llm-routing-overrides-provider-model-and-base-url.md) | Proposed | 2026-02-08 | Runtime, Core, Gateway, Flow, Code | Keeps provider/model as portable workflow routing; treats base_url as host policy |
| 0032 | [Package Dependency Boundaries and Gateway-First Apps](0032-package-dependency-boundaries-and-gateway-first-apps.md) | Proposed | 2026-05-06 | All | Clarifies Semantics/Memory placement, capability plugins, Core/Agent/Runtime/Gateway layering, app direction, and change impact |
| 0033 | [Install Profiles, Config Entrypoints, and Server Boundaries](0033-install-profiles-config-entrypoints-and-server-boundaries.md) | Accepted | 2026-05-08 | All | Defines Core/Gateway entry points, profile vocabulary, config precedence, and auth/CORS boundaries |
| 0034 | [Framework Release Sequence and Gates](0034-framework-release-sequence-and-gates.md) | Accepted | 2026-05-09 | All | Defines build-aligned release order, registry propagation gates, branch CI gates, and Gateway/root readiness discipline |
| 0035 | [Capability Routing Defaults](0035-capability-routing-defaults.md) | Accepted | 2026-05-24 | Core, Gateway, Flow, capability plugins | Defines input/output, embedding, and rerank capability routes with Core-owned persistence and Gateway control-plane access |
| 0036 | [Runtime-Owned Artifact Descriptor Contract](0036-artifact-descriptor-contract.md) | Accepted | 2026-06-06 | Runtime, Gateway, Observer, Core, capability plugins | Defines Runtime-owned artifact descriptors, access stats, legacy projection, and Gateway/Observer responsibilities |
| 0037 | [Hosted File Source Contract And WorkspacePath Authority](0037-hosted-file-source-contract-and-workspacepath-authority.md) | Accepted | 2026-06-11 | Flow, Gateway, Runtime, Observer, Code | Defines hosted `Artifact` / `Local File` / `Server File` source terms, Gateway-owned server-path authority, and the `WorkspacePath` target contract |
| 0038 | [Script Bootstrap and Gateway Console as the Install Experience](0038-script-bootstrap-and-gateway-console-install.md) | Accepted | 2026-09-23 | Root, Gateway, Core | One-line `install.sh`/`install.ps1` (uv) plus the gateway `/console` replace the planned GUI installer manager; signing only for native apps |
| 0039 | [Loading States: A Spinner Until the Data Is In, an Error Only Once the Read Has Failed](0039-loading-states-spinner-until-a-read-has-failed.md) | Accepted | 2026-10-18 | All clients (Console, Observer, Flow, Assistant apps, TUIs) | A spinner until a read answers; transient read failures retried 3 times in the client library; errors only after every try failed; writes sent once |
| 0040 | [Critical Workflows Live in the Flow Library and Are Published by the Operator](0040-critical-workflows-live-in-the-flow-library.md) | Accepted | 2026-10-25 | Flow, Gateway, Runtime, apps | Every workflow that runs for a person is a visual flow in Flow's library; agents only draft, the operator publishes from Flow; packaging follows publishing; native-loop agents are declared exceptions |
| 0041 | [No Hidden Effects After a Flow](0041-no-hidden-effects-after-a-flow.md) | Accepted | 2026-10-26 | Flow, Gateway, Observer, Runtime | On Flow End records the outcome (response, success, note); every effect toward a person is an explicit node (Notify me); the implicit notify pin is a labelled compatibility path never offered to new flows; every run exposes "After the run" (GET /runs/{id}/after) with each delivery and its channel |
| 0042 | [Every Checkout Stays in Step With Its Remote](0042-every-checkout-stays-in-step-with-its-remote.md) | Accepted | 2026-10-28 | Workspace, every repository | Fetch and fast-forward `main` before cutting a branch or worktree; cut from `origin/main`; pull right after any GitHub merge; sweep ahead/behind before a release; a diverged root `main` is merged, never rebased. |
| 0043 | [End-User Interfaces Show Readable Labels, Never Computer Ids](0043-readable-labels-never-computer-ids.md) | Accepted | 2026-10-28 | Every end-user surface, AbstractUIC | A voice, artifact, run or model is named by its readable label from what the gateway serves; opaque ids only in developer/diagnostic views or as copyable detail; an unknown name is said in words; informational notes are neutral; enforcement backlog of the known violations |
| 0044 | [Composable Activity and Expression Presentation](0044-composable-activity-and-expression-presentation.md) | Proposed | 2026-10-31 | Avatar, Entity, Runtime, Gateway, UIC, TUI | Separate lifecycle, activity refinements, momentary expression and stable persona; preserve v1 and host authority. |
| 0045 | [Conversational Questions and Clarification Deadlines](0045-conversational-questions-and-clarification-deadlines.md) | Accepted | 2026-10-31 | Agent, Flow, Runtime, Gateway, UIC, Assistant | Essential questions wait; clarifications may expire with a declared safe fallback; durable identity and resolution; no consent by silence. |

| 0046 | [Optional Public Conversation View](0046-optional-public-conversation-view.md) | Accepted | 2026-11-01 | Agent, Runtime, Gateway, UIC, Code, Assistant, Entity | Second public avatar/subtitle view, durable attributable replies, existing authority and technical view preserved; no mandatory graph. |
| 0047 | [Voice Transport Is Never an Attachment](0047-voice-transport-is-never-an-attachment.md) | Accepted | 2026-11-02 | Gateway, Runtime, Assistant, Code, Observer, Entity | Spoken-question recordings and read-aloud audio are tagged transport (`voice_dictation`/`voice_playback`), hidden by every conversation projection and client, never by file name. |
| 0048 | [Lists Show What Is Active and Recent First; Paused and Archived Live Behind Their Own Sections](0048-active-and-recent-first-paused-and-archived-sections.md) | Accepted | 2026-11-02 | Gateway, Assistant, UIC, Observer, Code, Entity | The gateway serves sessions and automations already ordered (active by last activity, then paused) with `section`, `last_activity_at` and `paused_automations_count`; clients draw active rows, a folded Paused section and Archived as served, never re-sorting; no `section` = today's view. |
| 0049 | [A Value Typed on an Input Takes the Input's Type](0049-typed-pin-literals.md) | Accepted | 2026-11-02 | Flow, Runtime | A typed pin default is stored as the input's JSON type; `any` pins sharing a template `typeVar` take the type their wires resolve (Compare `a`/`b`, Coalesce, getters' `default`); unresolved typed text is text; the type tag is visible, mismatches are flagged and block the run, rewires convert exactly; the runtime executes defaults as stored; its Compare reads text next to a number or true/false exactly by the editor's grammar and refuses text that is not one, naming the node (amended 2026-11-03). |
| 0050 | [CI Passes Here Before Any Push](0050-ci-passes-locally-before-any-push.md) | Accepted | 2026-11-03 | All packages | A push happens only after the repository's own PR and push-to-main jobs passed locally (`scripts/ci_local.sh`, every step, scratch HOME; every job in a fresh environment from the registries; release branches via `--release-tag`); no pull request is opened red by design — a branch needing an unpublished sibling stays local; a red main is an incident fixed or reverted within the hour; no wall-clock assertions by default; readiness means the server answers HTTP. |
| 0051 | [Root Releases Are Operator-Validated; Test Tiers; Dependents Re-Release Only When Needed](0051-operator-validated-root-test-tiers-dependents-when-needed.md) | Accepted | 2026-11-04 | All packages, root | Tier L (docs, copy, icons, CSS, a dropdown, a catalog/model entry, a changelog, a pin bump) runs the changed files' tests + lint/type-check + the package build; tier F (shared code paths, concurrency/lifecycle, schemas/contracts, release branches) runs the full PR + main job set (`ci_local.sh --tier light|full`, backlog 1116; by hand where a repo has no test mapping yet); a dependent re-releases only when it needs the new API/behaviour or its profile would be inconsistent (the wave lead decides and records; the operator may override); the wave ends with a candidate (packages below root published, the stack redeployed locally, the website rebuilt and served locally, a written report) that the operator tests personally; only the operator declares the release, then the root pins exactly the tested versions (`==`, never floors). |
| 0052 | [Digital Identity: One Record per Entity, a Recorded Default, a Derived Track Record and Reputation, Everything Reached by Reference](0052-digital-identity.md) | Proposed | 2026-11-04 | Runtime, Gateway, Entity, Assistant (Watch), Observer, Avatar | One runtime-owned `<home>/identity.json` per entity (avatar design + colour + voice, `rev`, `set_by`), written at birth by a deterministic default and changed only on purpose with validation and a biography row; `identity_ref` (`entity:castor#3`) rides runs, TTS, meets and public rows; a fingerprint from the manifest; a track record (sessions, runs, successes, failures, tokens) and trust per task kind (`(s+1)/(s+f+2)` with its support and evidence) derived from existing records, nothing new stored. |
| 0053 | [User-Interface Rules: Professional, Untruncated, Faithful, Shared](0053-user-interface-rules.md) | Accepted | 2026-11-07 | Every app, console and device screen | Quiet emphasis, nothing truncated, values as recorded, one look from the AbstractUIC kit, few choices with one scope, no duplicate chrome, 400 px first-class. |
| 0054 | [Stored Text Is Never Truncated: Store the Verbatim, Let the Consumer Decide](0054-stored-text-is-never-truncated.md) | Accepted | 2026-11-08 | Runtime, Memory, Gateway, Note, apps | No stored summary, title, digest or gist is ever cut; short forms are derived at read time from plain text; rendering may fold, storage may not; the only exception is a recorded, measured API bound. |
| 0055 | [No Worktrees; One Branch at a Time, Always From Updated Main; Coredoc on Every Commit](0055-no-worktrees-one-branch-from-updated-main.md) | Accepted | 2026-12-30 | All repos, all agent sessions | Git worktrees banned (harness worktree isolation included); `git pull` main before work and before any branch; at most one live branch per session, merged back before the next; every merge/commit carries its coredoc delta (docs, CHANGELOG, version, llms*). |
| 0056 | [Configuration Is Flags and Settings Pages; Environment Variables Are for Credentials Only](0056-configuration-is-flags-and-settings-env-vars-are-credentials.md) | Accepted | 2026-12-30 | All packages | Every tunable is a --flag, settings file or settings page with a documented default; env vars carry credentials only; existing NAME_* knobs are debt migrated on next touch; first mover: abstractgateway's ABSTRACTGATEWAY_MAX_CONCURRENCY and siblings. |
| 0057 | [Refresh Every Repository Before Working On It](0057-refresh-every-repo-before-working-on-it.md) | Accepted | 2026-12-30 | All repos, all agent sessions | `git fetch` precedes the first read or write of any repo in a session; behind = pull; dirty+behind = one `checkpoint` commit, then merge and resolve; diverged = merge, resolve, push finished work, name mid-flight work's owner; published versions win version conflicts; a feature branch stays checked out while `main` refreshes via `fetch origin main:main`. |
| 0058 | [One Gateway Is One City](0058-one-gateway-is-one-city.md) | Accepted | 2027-01-01 | Gateway, Agorahub, Runtime, Core, all apps | A city = the gateway's doors + one city hall (the social store) + a district of runtimes behind one wall — trust, backup, data-dir and address are the SAME boundary; a new city is born only for a new trust/backup boundary, never for namespacing; every entity home binds to exactly one city; the "region" word is dead — below cities sit only the machine substrate (grants nothing) and a transport-only directory file. |
| 0059 | [The Vocabulary Ladder: Every Word Has One Meaning](0059-the-vocabulary-ladder.md) | Accepted | 2027-01-01 | All packages, all renderers | Agent = a run with a task (scoped summons, never a mention target, no registry); entity = a home with a name; resident = the being's front desk; seat = a role and responsibility (settlement record travels with the seat; occupancy one-at-a-time, ledger-visible); room = a project's place of knowledge and its archive; floor = independent rooms + one hub-enforced meeting room; building = vocabulary, never machinery; every rung above the agent is one channel row with a `kind`. |
| 0060 | [The City Hall: Never Runs a Turn, Never Forgets](0060-the-city-hall.md) | Accepted | 2027-01-01 | Agorahub, Gateway, Runtime, Continuum | The social store holds no model, tools or resident; arbitration is not replay; retraction flags and never deletes (retention-with-flag + version history scheduled, the gap stated only in this ADR); every row kind declares projection-or-social-record with an eviction precondition; influence enters through recorded deliveries carrying (channel, seq, row-hash), and the hall logs every read it serves. |
| 0061 | [Asset Custody: Refs, Capability Tokens, Mint Follows Custody](0061-asset-custody-and-capability-refs.md) | Accepted | 2027-01-01 | Agorahub, Gateway, Core, Agent | Messages carry refs, never asset bytes (enforced at post time); tokens exist only where a ref crosses a city wall — minted by the custodian city, audience-bound to the birth-scope's members, expiring with member re-mint; intra-city dereference is door auth + room membership, no tokens; a space never mints over member assets; the asset store is per-city, inside the wall. |
| 0062 | [Inter-City: One Peering Protocol, Spaces, One Admission Door](0062-inter-city.md) | Accepted | 2027-01-01 | Gateway, Agorahub, Entity, Agent | One peering protocol with seat@city names and origin-stamped entries; inter-city spaces are hub-only micro-cities archiving into every member city; the embassy channel is content-empty, hall-enforced; devices attach to one home city, guests are push-from-home and origin-keyed for one-act revocation; registrar + invitations merge into one admission door (run/account/role/guest) as a step-5 entry gate. |
| 0063 | [One Console Multi-Homed, One Operator Attested Once](0063-one-console-one-operator.md) | Accepted | 2027-01-01 | Continuum, Gateway, Agorahub, all consoles | The single pane of glass is the existing console holding one session per city — mark provenance, never merge scopes, never a meta-console app; the operator is one keypair honored by every city's doors as the grant-minting root, with self-certifying rotation (a bare directory edit changes nothing). |

### Package-Specific Decisions

See also package-level ADRs:
- `abstractruntime/docs/adr/` - Runtime-specific decisions
- `abstractvoice/docs/adr/` - Voice-specific decisions
- `abstractcore/docs/backlog/006-architecture-decision-records.md` - Core ADR proposal

## ADR Template

```markdown
# ADR-NNNN: Title

## Status
[Proposed | Accepted | Rejected | Deprecated | Superseded by ADR-XXXX]

## Dates
- Proposed: YYYY-MM-DD
- Accepted: YYYY-MM-DD (or TBD)
- Rejected: YYYY-MM-DD (optional)
- Deprecated: YYYY-MM-DD (optional)

## Context
What is the issue we're facing? What constraints exist?

## Decision
What is the change we're making?

## Consequences

### Positive
- Benefits

### Negative
- Trade-offs

### Neutral
- Other impacts

## Packages Affected
- List of packages this decision impacts

## Related
- Links to related ADRs, backlogs, code
```

## Adding New ADRs

1. Create `docs/adr/NNNN-short-title.md`
2. Use the template above
3. Set status to "Proposed" initially
4. After team review, update to "Accepted"
5. Update this README index

## Relationship to Package ADRs

- **Framework ADRs** (this directory): Cross-cutting decisions affecting multiple packages
- **Package ADRs** (e.g., `abstractruntime/docs/adr/`): Package-specific implementation decisions

When a package ADR has framework-wide implications, consider promoting it to a framework ADR.
