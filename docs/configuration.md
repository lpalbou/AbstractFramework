# Configuration

This page answers two practical questions:

1. **What do I need to configure first to be productive?**
2. **Where do defaults live in a Core-first vs Gateway-first setup?**

Key principle: **Core owns model/provider defaults; Gateway owns durable execution and operations.**

---

## Core-first quick start

### Interactive wizard (recommended)

```bash
abstractcore --config      # guided setup — persists to ~/.abstractcore/config/
abstractcore --status      # show current config
abstractcore --install     # check readiness + download missing assets
```

The wizard walks through: default provider/model, base URLs, API keys, vision fallback, audio/video strategies, embeddings, and logging. Config is stored in `~/.abstractcore/config/abstractcore.json`.

### Manual environment variables

**Ollama** (local, free):

```bash
export OLLAMA_HOST="http://localhost:11434"
```

**OpenAI-compatible server** (LM Studio, vLLM, LocalAI, llama.cpp):

```bash
export OPENAI_BASE_URL="http://127.0.0.1:1234/v1"
export OPENAI_API_KEY="local"
```

**Cloud APIs**:

```bash
abstractcore --set-api-key openai <key>
abstractcore --set-api-key anthropic <key>
```

The keys are saved in AbstractCore's configuration (also from `abstractcore --config`) and win
over `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` in the environment.

---

## Gateway-first quick start

### Defaults and explicit settings

A bare `abstractgateway serve` needs no configuration: it listens on `127.0.0.1:8080`, turns user
auth on and keeps its data in the per-user data folder. Choose another data folder with
`serve --data-dir <folder>`. Browser apps on `http://localhost:*` and `http://127.0.0.1:*` may
always call it; allow other origins with
`abstractgateway network set --allowed-origins https://ui.example.com`.

When user auth is enabled, `abstractgateway serve` ensures `default/admin`
exists and writes the first browser-login token to
`<data dir>/auth/bootstrap-admin-token`. Users sign in with a
Gateway user id and that user's token, then browser apps keep only an opaque
Gateway session. `ABSTRACTGATEWAY_AUTH_TOKEN` remains available for legacy
server/operator bearer-token deployments, but it maps to `local-admin` and is
not a browser sign-in token.

Gateway serves `/console` for account/runtime summary, admin user management,
optional user email metadata, token rotation, retained runtime transfer/purge,
provider connections, and multimodal capability defaults selected from
available providers. Deleted users leave retained runtime reservations;
admins can transfer retained runtime data to an existing same-tenant user or
purge the retained runtime directory before releasing the runtime id for reuse.

### Workflow bundles

The gateway serves its shipped workflow bundles (`basic-agent`, `coding-agent`, `deep-research`,
`co-scientist`, and more). To serve your own bundle registry instead, start it with
`abstractgateway serve --flows-dir <your bundle folder>`, or publish bundles through the
gateway API from AbstractFlow. The gateway remembers the workflow folder it serves (in its data folder), so later starts keep it without the parameter.

### Start

```bash
abstractgateway serve --host 127.0.0.1 --port 8080
```

`--host` and `--port` override the gateway's stored Network setting for this start. Without them,
`serve` uses the setting (`localhost` on port 8080 until you change it).

### Network exposure

The Network setting decides who can reach the gateway: `localhost` (this computer only), `lan`
(devices on your local network) or `internet` (public; you provide TLS and port forwarding). It is
stored in the data directory and applied at each start, including starts from the login item:

```bash
abstractgateway network status
abstractgateway network set lan --port 8080
abstractgateway network set --allowed-origins https://gateway.example.com
```

The console's network panel and the menu-bar icon change the same setting. See
[Network setting](install.md#network-setting-who-can-reach-the-gateway) and
[Gateway security](guide/gateway-security.md).

---

## Agent session settings

These gateway settings shape every agent conversation, whatever client starts it. Each one is
available in the web console, the terminal console and the command line
(`abstractgateway config get|set|unset <key>`); writes are admin-only and audit-logged, and the
read shows where the value comes from. What they mean for users is in
[Agent sessions](agent-sessions.md).

| Setting | What it decides | When nothing is saved |
|---|---|---|
| `agents.default_workflow.<interface>` | The workflow that answers an agent interface (`[catalog:]bundle[@version]:flow`) | `abstractcode.agent.v1`: the shipped `basic-agent`; `abstractassistant.agent.v1`: none, the Assistant runs its built-in orchestrator |
| `agents.streaming_default` | Whether interactive runs stream replies live when the client does not say | off |
| `skills.shelf` | The folder the gateway reads skills from | the gateway's own copy of the curated shelf, `<data dir>/skills/registry`, refreshed at each start |
| `workspace_builtin_deny` | Whether runs get the built-in deny list (credential folders, the gateway's data folder) | on; the workspace browser hides those folders either way |

Each client keeps its own choices next to these: its workflow pick (or "Gateway default") and its
**Stream replies** choice (Gateway default, On, Off). AbstractCode keeps them in
`~/.abstractcode/prefs.json` for the terminal and in the browser for the web client; the Assistant
in `~/.abstractassistant/preferences.json`.

Reference: [AbstractGateway configuration](https://github.com/lpalbou/AbstractGateway/blob/main/docs/configuration.md).

---

## Model/provider defaults (capability routes)

AbstractCore organizes defaults as **capability routes** — stable slots scoped by capability, not by application:

| Route | Meaning |
|---|---|
| `input.text` | Canonical LLM text model for understanding and generation |
| `output.text` | Read-only derived view of `input.text` |
| `input.image` | Image-understanding fallback when `input.text` is not vision-capable |
| `input.video` | Video-understanding fallback when native video/frame support is not available or should be overridden |
| `input.voice` | Speech-to-text fallback for audio attachments |
| `input.sound` | Non-speech audio/SFX understanding route, not a speech transcription route |
| `input.music` | Music-audio understanding route, not a speech transcription route |
| `embedding.text` | Default embeddings model |

### Set defaults in Core (single-host)

```bash
abstractcore config set-default input.text \
  --provider ollama \
  --model qwen3:4b-instruct

abstractcore config defaults
```

The older `abstractcore --set-global-default ...` and
`abstractcore --set-capability-default ...` flags remain supported for
compatibility. The `abstractcore config ...` form is the preferred explicit
route-default syntax.

Model discovery for LLM and embedding defaults can filter by Core route keys,
for example `capability_route=input.image,output.text`,
`capability_route=input.sound,output.text`, or
`capability_route=embedding.text`. Generated image/video/voice/sound/music
defaults use capability plugin catalogs instead, so plugin readiness and
download/setup state are not stored in `model_capabilities.json`.

AbstractFlow uses the same Gateway/Core discovery contract for text model
authoring. Text provider/model selectors ask Gateway for `output.text` models,
and the Models Catalog node can store a capability route such as
`input.image,output.text` so workflows can discover the provider's models for a
specific input/output shape at run time. Flow stores only selection intent; Core
and Gateway remain the source of truth for model capability metadata.

### Reasoning and thinking controls

AbstractCore exposes a provider-neutral `thinking` generation option for models
that support explicit reasoning controls. Gateway accepts the same field on
`POST /api/gateway/runs/start` and stores it as `_runtime.thinking` for the
run:

```json
{
  "bundle_id": "basic-agent",
  "input_data": {"prompt": "Plan the migration"},
  "thinking": "high"
}
```

Flow LLM Call and Agent nodes also expose a Reasoning selector and a `thinking`
input pin. A node setting or pin value overrides the run default for that node;
leaving it on Auto inherits the Gateway/runtime default. Core performs the
provider-specific translation or unsupported-parameter handling.

### Core provider endpoint profiles

For reusable OpenAI-compatible endpoints, configure a named Core provider
profile once and point route defaults at its virtual provider id:

```bash
export OVH_AI_API_KEY="..."

abstractcore config set-provider ovh-provider \
  --family openai-compatible \
  --base-url https://oai.endpoints.kepler.ai.cloud.ovh.net/v1 \
  --api-key $OVH_AI_API_KEY \
  --name "OVH Provider" \
  --description "OVH hosted OpenAI-compatible endpoint"

abstractcore config models ovh-provider

abstractcore config set-default input.text \
  --provider endpoint:ovh-provider \
  --model Qwen3.5-9B
```

`endpoint:ovh-provider` is the reusable public id. The URL and key stay in the
Core config file, not in exported workflows. Use
`abstractcore config providers --json` to list profiles; raw keys are not
printed.

If you want the config to store an environment reference instead of the expanded
secret value, pass the variable literally, for example `--api-key
'$OVH_AI_API_KEY'`.

### Set defaults through the Gateway (control plane)

In gateway-first deployments, set defaults via gateway tooling so the execution host stays consistent:

```bash
abstractgateway-config set-default input.text \
  --provider ollama \
  --model qwen3:4b-instruct

abstractgateway-config defaults
```

The gateway can update route defaults, but the default schema and file format
are Core-owned. When Gateway user auth is enabled, the Gateway baseline is
stored as a Core config file:

```text
<data dir>/config/abstractcore.json
```

Per-user writes through
`/api/gateway/config/capability-defaults/{kind}/{modality}` or
`/api/gateway/config/capability-defaults/{kind}/{modality}/{task}` are stored
as a runtime-scoped Core config file:

```text
<data dir>/users/<tenant>/<runtime>/runtime/config/abstractcore.json
```

User runtime defaults override the Gateway baseline only for that runtime, so
one user's provider/model defaults do not mutate another user's defaults.
Gateway does not read `config/capability_defaults.json` overlay files; if you
have one from an older deployment, recreate those defaults with
`abstractgateway-config set-default ...`.

### Gateway provider connections

Gateway Console also lets signed-in users create reusable provider connections
through a guided setup flow for OpenAI, Anthropic, OpenRouter, Portkey, LM
Studio, Ollama, and custom OpenAI-compatible endpoints. A connection stores a
display name, description, provider family, optional base URL, optional API key,
and optional advanced model allowlist. The raw API key is write-only through the
API/UI and is not returned in discovery responses. AbstractCore owns model
capability metadata, so normal setup does not ask users to classify models
manually.

The **Providers** tab is where endpoint base URLs and API keys are configured.
Its **Test** action calls the selected provider or endpoint and previews model
discovery before saving. Leaving all advanced model restrictions unselected
keeps live discovery active; selecting models stores a fixed allowlist for that
profile. The **Multimodal Capabilities** tab intentionally does not ask for a
base URL or API key: it maps each capability route to one available provider
and one discovered/allowed model. Available providers include saved Gateway
provider connections plus direct providers such as `openai` or `anthropic`
when their required key is already present in scoped Core config or process
environment. LM Studio and Ollama also appear automatically when Gateway can
reach their configured or default local endpoints and discover models from
them.

The **Sandbox** tab uses the same provider/default contract. Choose a configured
capability route, then send a short prompt. Text chat uses the selected text
default, and generated media routes such as `output.image.text_to_image`,
`output.video.text_to_video`, `output.voice`, `output.sound`, or
`output.music` run through that route's configured provider/model and return
the generated artifact link. Image edit, image upscale, and image-to-video use
separate defaults: `output.image.image_to_image`,
`output.image.image_upscale`, and `output.video.image_to_video`. Gateway
Console presents these concrete generated-media routes instead of the broad
`output.image` and `output.video` compatibility defaults.

`input.voice`, `input.video`, `input.sound`, and `input.music` are fallback gates, not hidden
package probes. If a route is unconfigured and the primary text model cannot
handle that input natively, the request fails with a configuration error rather
than silently using an installed speech, vision, audio, or music package.
`input.video`, `input.sound`, and `input.music` can be reported as covered by
`input.text` when the text model supports those inputs; operators can still
override them with dedicated routes.

After creation, the profile appears in provider discovery as a virtual provider
id such as `endpoint:office-vllm`. Use that provider id in AbstractFlow nodes or
Gateway capability defaults, then select a discovered/allowed model normally.
At run time Gateway resolves the virtual provider into the real provider family,
base URL, and key for the current runtime call; workflow JSON and exported
bundles should not contain raw secrets.

---

## Email accounts

Email is configured as settings, never through environment variables:

- **On a gateway, per user**: each person has an **email address** (where sign-in codes and
  notifications go; set in **Create user** or on the account page) and connects their own
  **mailbox** (**IMAP** with address and password, the server fields visible and pre-filled, or
  **Google** or **Microsoft** sign-in) on their account page: the web console's **Accounts** page
  (**Email** on their own row), the terminal console (`@` on the
  Accounts screen) or
  `PUT /api/gateway/me/email`. The mailbox lives in that user's own data folder with its
  credentials encrypted. The same page holds the two notification switches (**Job failed**,
  **Approval needed**, on by default), the **Agent email tools** switch (off by default) and, under
  **Advanced**, the recipient rules (a new account starts with an allowlist holding the user's own
  email address), the send limits (100 per hour, 1000 per day by default) and the watch folder. A connected
  mailbox also gives the user sign-in by email on the sign-in page. Administrators decide what is
  available with one switch, **Mailboxes for users**, and two under **Advanced** (**Agent email
  tools for users**, **Sign-in by email**), all on by default, and never see mail content. See [Email integration](guide/email-integration.md) and
  [AbstractGateway: Email](https://github.com/lpalbou/AbstractGateway/blob/main/docs/email.md).
- **AbstractCore on its own**: one account for the install, with `abstractcore email connect
  --address <address> --imap-host <host> --smtp-host <host> --password <value>`, the core web console's
  **Email** tab or the core terminal console's Email screen. From a script, `--password-stdin` (and
  `--client-secret-stdin` for an OAuth client secret) reads the secret from stdin so it never
  appears on a command line. See
  [AbstractCore: Email](https://github.com/lpalbou/AbstractCore/blob/main/docs/email.md).

The `ABSTRACT_EMAIL_*` environment variables and the email accounts file are no longer read: a
gateway or a core install that still has them imports that account once into the new settings, then
names each variable still set and the setting that replaced it.

---

## Storage and persistence

### Gateway data directory

The gateway's data folder (the per-user data folder by default, `serve --data-dir` to choose
another; `abstractgateway-config status` prints it) is the durability root:

- Run state
- Ledger history
- Artifacts (files, media, big payloads)
- Schedules
- Conversation workspaces (`workspaces/session-…`)
- The seeded skill shelf (`skills/registry`)
- Settings saved from the consoles and `abstractgateway config`

With the built-in deny list on (the default), runs cannot use it outside their own conversation
folder.

**Back up this directory** if you care about long-lived runs and audit trails.

### Optional SQLite backend

For production deployments, you can use SQLite for run metadata (artifacts stay file-backed):

```bash
export ABSTRACTGATEWAY_STORE_BACKEND=sqlite
export ABSTRACTGATEWAY_DB_PATH="<data dir>/gateway.sqlite3"
```

### Core config directory

`~/.abstractcore/config/` stores persisted provider keys, base URLs, and
defaults for direct Core usage (written by `abstractcore --config` or
`abstractcore config ...`). You can target another config explicitly with
`ABSTRACTCORE_CONFIG_FILE`, `ABSTRACTCORE_CONFIG_DIR`, or
`abstractcore config --config-file /path/to/abstractcore.json ...`.

---

## Client configuration (Observer / Flow Editor / Code Web UI)

Opened from the gateway console's **Apps** page, every browser app is served by the gateway at
`/apps/<app>/` and signed in already: there is nothing to configure. Run on its own, a browser
app takes the gateway's address as a launch flag, `--gateway-url <url>` (the same flag in every
app and terminal client); without it, it uses the local gateway pointer
(`~/.abstractframework/gateway.json`, written by the installer) when there is one.

A browser UI run on its own needs two things:

- **Gateway base URL** (example: `http://127.0.0.1:8080`)
- **Gateway user + user token** in hosted user-auth mode

Local single-user tools can still use `ABSTRACTGATEWAY_AUTH_TOKEN` as an
operator token. Hosted browser apps should exchange user tokens for Gateway
browser sessions and should not store bearer tokens in browser storage.
AbstractFlow, AbstractCode Web, and AbstractObserver use this hosted
browser-session path when you provide a Gateway user id.

When these browser UIs are served from a non-loopback hostname, the Gateway URL
comes from the UI server configuration. Browser-supplied Gateway URL changes
are rejected unless the app-specific remote override is enabled behind your own
access control.

### AbstractObserver

```bash
npx @abstractframework/observer --gateway-url http://127.0.0.1:8080
```

Sign in with a Gateway user and that user's token in the UI. Observer exchanges the token for an app-scoped browser
session and does not persist the token in browser settings.

### Flow Editor

```bash
npx @abstractframework/flow --gateway-url http://127.0.0.1:8080
```

### Code Web UI

```bash
npx @abstractframework/code --gateway-url http://127.0.0.1:8080
```

Open the address it prints and sign in.

---

## Multimodal capability plugins

Modalities are optional and become available when installed:

| Plugin | Capability | API surface |
|---|---|---|
| `abstractvoice` | Voice | `llm.voice` / `llm.audio` |
| `abstractvision` | Images | `llm.vision` |
| `abstractmusic` | Music | `llm.music` |

**Plugins are configured on the host that actually executes** (local app or gateway host), because that's where model downloads and hardware constraints apply.

---

## Per-project configuration references

This repo covers the overview. Each component repo owns its detailed configuration surface:

- **AbstractCore**: [centralized config](https://github.com/lpalbou/AbstractCore/blob/main/docs/centralized-config.md), [prerequisites](https://github.com/lpalbou/AbstractCore/blob/main/docs/prerequisites.md)
- **AbstractGateway**: [configuration](https://github.com/lpalbou/AbstractGateway/blob/main/docs/configuration.md), [security](https://github.com/lpalbou/AbstractGateway/blob/main/docs/security.md)
- **AbstractVoice**: [installation](https://github.com/lpalbou/AbstractVoice/blob/main/docs/installation.md), [model management](https://github.com/lpalbou/AbstractVoice/blob/main/docs/model-management.md)
- **AbstractVision**: [configuration](https://github.com/lpalbou/AbstractVision/blob/main/docs/reference/configuration.md), [backends](https://github.com/lpalbou/AbstractVision/blob/main/docs/reference/backends.md)

---

## Related docs

- **[Getting Started](getting-started.md)** — first run Core-first or Gateway-first
- **[Architecture](architecture.md)** — what lives where and why
- **[Glossary](glossary.md)** — capability routes, durable execution terms
- **[Troubleshooting](troubleshooting.md)** — provider, connection and sign-in problems
