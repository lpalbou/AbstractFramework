# AbstractFramework

**Write once. Generate everything.**

A modular, open-source ecosystem for building **durable, observable, multimodal** AI systems. Text, voice, image, video, music — one unified interface, any provider, any model, local or cloud.

AbstractFramework is an ecosystem of composable packages for building AI systems that work in operational reality:

- **Durable by default**: workflows **pause and resume** safely (survive crashes and restarts)
- **Observable**: an append-only **ledger** so any UI can reconstruct state by replaying history
- **Controlled actions**: explicit boundaries for **tool execution**, approvals, and evidence
- **Multimodal**: capability plugins (voice, vision, music) that stay out of your way until you need them

Think of it as an **agentic OS**: durable runs + replay-first observability + multimodal capabilities — write once, run across providers and deployment modes.

**What's new in 0.15.0** ([CHANGELOG](CHANGELOG.md#0150---2026-11-29)): a failure never turns an automation off, and one
that stopped on an error comes back by itself; automations read like a chat and are edited with one shared form in
Observer and the Assistant; on the computer that runs the gateway, `abstractcode` works with nothing to set up, and
"Open in Terminal" opens as the person signed in; the gateway remembers its workflow folder, set with the optional
`serve --flows-dir` (the `ABSTRACTGATEWAY_FLOWS_DIR` variable is no longer read). Two runs of the same workflow no
longer mix their values, a shell command reports a failing pipeline stage, and the console shows a loading ring on
every tab. Pins AbstractGateway 0.26.0, AbstractCore 2.41.0, AbstractRuntime 0.22.1, AbstractAgent 0.7.0,
AbstractAssistant 0.20.0, AbstractVision 0.3.39, Observer 0.14.0 and AbstractCode 0.16.0.

**What's new in 0.14.5** ([CHANGELOG](CHANGELOG.md#0145---2026-11-25)): on Windows, Update works from the gateway's tray,
its web and terminal consoles and `abstractgateway update` (AbstractGateway 0.24.1): the installer runs in its own PowerShell
window, stops the gateway, updates everything and starts it again. An install older than 0.14.5 still updates once with the
one-line install.

**What's new in 0.14.4** ([CHANGELOG](CHANGELOG.md#0144---2026-11-25)): on Windows, agents' shell
commands run inside the command sandbox under every workspace setting, "Deny everything, allow
listed workspaces" and a read-only default included, instead of being refused there; a drive the
sandbox cannot protect (exFAT, FAT, a network share) is named in each command's result. In
AbstractCode web you can rename a conversation from its card in the sidebar; the gateway keeps the
name, so it follows you to other browsers and devices.

> **Prerequisites**: none for the one-line install below (it provisions Python and, optionally, Node.js). For a manual install: Python 3.10–3.13, Node.js 18+ for browser UIs, and an LLM backend (Ollama, LM Studio, vLLM, or a cloud API key).

---

## Install

- **Mac, no Terminal:** download and double-click
  [AbstractFramework-Installer.pkg](https://github.com/lpalbou/AbstractFramework/releases/latest/download/AbstractFramework-Installer.pkg).
  The package is not signed with an Apple Developer ID, so the first time macOS blocks it: open
  **System Settings > Privacy & Security**, click **Open Anyway** next to the installer's name and
  confirm. A Terminal window then shows each step; press Return at its one question.
- **macOS / Linux, one line:**

  ```bash
  curl -LsSf https://abstractframework.ai/install.sh | sh
  ```

- **Windows 10 22H2+ / 11** (PowerShell):

  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://abstractframework.ai/install.ps1 | iex"
  ```

To upgrade, run the same line again (on a Mac, double-clicking **Install AbstractFramework.command**
again does the same), or, on macOS and Linux, press **Update** in the web console, the terminal console or the menu-bar
icon: each runs the same installer, which installs the latest AbstractFramework release, keeps your
settings, options and data, and lists what changed. Coming from 0.6.1 or earlier, re-run the line
once: it reads your earlier options from what is installed (or repeat them once), and the Update
button of gateway 0.7.1 cannot upgrade. Gateway only, apps, and version checks:
[Upgrade](docs/install.md#upgrade).

On Linux or Windows with an NVIDIA GPU (`nvidia-smi` works), the installer picks the `gpu` profile:
PyTorch and llama.cpp on CUDA, Whisper on the GPU, Diffusers image generation. On Linux it needs
NVIDIA driver 580 or newer; measured install and per-capability timings on a Quadro RTX 5000 with
Ubuntu 26.04 are in GPU on Linux. The Windows gpu install is implemented but not yet validated on
real NVIDIA hardware. See [GPU on Linux](docs/install.md#gpu-on-linux-nvidia) and
[GPU on Windows](docs/install.md#gpu-on-windows-nvidia).

The installer sets up the gateway in your user account (no admin password, no system Python),
with local voice (Supertonic text-to-speech and Whisper speech-to-text; the default voice downloads
once: `abstractgateway models download supertonic supertonic-3`), asks whether to start it
at login (Enter = yes; an unattended install leaves it off and says how to turn it on), starts it
on `127.0.0.1:8080`, and opens its web console in your browser already signed in. A first-run guide
then sets up a local engine (Ollama, LM Studio, MLX, llama.cpp), downloads a model that fits your
machine, and lists the apps; the gateway serves them on its own address at `/apps/<app>/`. The
**Setup** button at the bottom of the console's sidebar runs the guide again, keeping your choices
unless you replace them. The installer also builds the terminal console, `abstractgateway-console` (it needs a C compiler;
without one the installer says it skipped it and how to add one), which runs the same guide on
a server without a browser and offers itself at the end of an install over SSH
([Headless or remote machine](docs/install.md#headless-or-remote-machine)).

Every failure says what to do next; running the installer again repairs the install in place. To
remove it, run `curl -LsSf https://abstractframework.ai/uninstall.sh | sh` (macOS: or double-click
`Uninstall AbstractFramework.command`, in `~/Library/Application Support/AbstractFramework/Installer`
after a package install). On a Linux server, see [Deploy on a Linux server](docs/deploy-linux.md).
Step by step, the failure table, options (`--with-apps`, `--with-ollama`, `--print`, …):
[Install](docs/install.md). Something not working: [Troubleshooting](docs/troubleshooting.md).

Already have Python? Either entry point works the same way: start it, then open the link it prints.

```bash
pip install abstractcore && abstractcore serve        # http://127.0.0.1:8000/console#claim=…
pip install abstractgateway && abstractgateway serve  # http://127.0.0.1:8080/console#claim=…
```

Both consoles let you browse models that fit this machine, download and delete them (**Models**),
and detect and install local engines (**Engines** in the Core console, **Providers** in the gateway
console); every action also shows its command-line
equivalent (`abstractcore models …`, `abstractcore engines …`, `abstractgateway models …`).

---

## Two entrypoints

Start lightweight with just the LLM library, or go all-in with a production gateway. Both paths lead to the same ecosystem.

### 1) AbstractCore — LLM SDK + OpenAI-compatible `/v1` server

Start here if you need a lightweight LLM library for scripts, notebooks, or existing applications. No infrastructure required — just `pip install` and call. Add multimodal capabilities with plugins as you grow.

- 9+ providers with identical API (local + cloud)
- Universal tool calling, structured output, streaming
- Media handling (images, PDFs, audio, video)
- OpenAI-compatible HTTP server mode (`/v1`)
- Multimodal via capability plugins (Voice, Vision, Music)

```bash
pip install abstractcore              # light: every remote provider (OpenAI, Anthropic, OpenRouter, Ollama, LM Studio, ...)
pip install "abstractcore[apple]"     # + the local engines of an Apple silicon Mac (MLX, voice, image, video, music)
pip install "abstractcore[gpu]"       # + the local engines of an NVIDIA or AMD machine (vLLM, voice, image, video, music)
```

```python
from abstractcore import create_llm

llm = create_llm("ollama", model="qwen3:4b-instruct")
resp = llm.generate("Explain durable execution in 3 bullets.")
print(resp.content)
```

`abstractcore serve` starts the `/v1` server on `127.0.0.1:8000` and prints a one-time link to its
web console (Overview, Models, Engines, Providers). The same Models and Engines screens are
available from the command line (`abstractcore models catalog|list|download|delete`,
`abstractcore engines status|install`) and in the terminal console
(`cargo install abstractcore-console`).

AbstractCore gives you one interface for provider switching, tools, structured output, and media — as a Python SDK or via `/v1` for any OpenAI-compatible client.

### 2) AbstractGateway — durable run control plane (HTTP/SSE APIs)

Start here if you're building persistent AI applications — agents that run for hours, workflows that survive crashes, scheduled tasks. The gateway is your AI control plane: durable runs with ledger replay/streaming and thin clients that can attach/detach across devices.

- Durable execution that survives crashes and restarts
- Append-only ledger (replay-first) for auditability
- Automations: a workflow that runs on a fixed interval, when an email arrives, or on demand, kept as a readable conversation ([Automations](docs/automations.md))
- Email for each user: your email address receives sign-in codes and notifications; connect your own mailbox (IMAP, Google or Microsoft) to get failed jobs, approvals and automation results by email, and let your agents use email tools when you switch them on ([Email integration](docs/guide/email-integration.md))
- Multi-client: terminal, browser, tray, Telegram, email
- Start on one device, continue on another: the web console and every browser app work on phones,
  tablets and any window size ([Phones and tablets](docs/guide/deployment-iphone.md))

```bash
pip install abstractgateway
abstractgateway serve
```

With no auth configured, `abstractgateway serve` binds `127.0.0.1:8080`, enables user auth,
creates `default/admin` in the per-user data folder, and prints a one-time sign-in link
(`http://127.0.0.1:8080/console#claim=…`, valid 10 minutes, this machine only). Open it to reach the
web console and its first-run guide. `abstractgateway claim` mints a new link;
`abstractgateway service enable` (or the console's **Start at login** switch) starts the gateway at
login.

Browser apps on `http://localhost:*` and `http://127.0.0.1:*` may always call it. To choose
another data folder or allow another browser origin:

```bash
abstractgateway serve --data-dir "$PWD/runtime/gateway"
abstractgateway network set --allowed-origins https://ui.example.com
```

To serve your own workflow bundles instead of the shipped ones, start the gateway with
`abstractgateway serve --flows-dir <your bundle folder>`. The gateway remembers the workflow folder it serves (in its data folder), so later starts keep it without the parameter.

Out of the box this serves a ready set of workflows — a verify-gated coding
agent, `deep-research`, and `co-scientist` among them. See
[shipped workflows](https://github.com/lpalbou/AbstractGateway/blob/main/docs/shipped-workflows.md).

The `admin` user token is kept in `<data dir>/auth/bootstrap-admin-token`; use it to sign in to
AbstractFlow, AbstractCode Web or AbstractObserver, or to the console without a claim link.
`ABSTRACTGATEWAY_AUTH_TOKEN` remains a legacy server/operator bearer token; it is not a browser
sign-in token.

Monitor runs from a browser, or from a terminal with the gateway console. The console's **Apps**
page installs, opens and updates the browser apps and the Assistant (**Update to x.y.z** when a newer
release exists); the browser apps are served by the gateway at `/apps/<app>/`
(`http://127.0.0.1:8080/apps/observer/`), so one address (and one SSH tunnel) reaches them all:

```bash
npx @abstractframework/observer --gateway-url http://127.0.0.1:8080   # or run one on its own

cargo install abstractgateway-console   # Rust 1.87+; the installer builds it for you
abstractgateway console                 # opens it signed in (gateway 0.15.6+); or by hand:
abstractgateway-console --gateway-url http://127.0.0.1:8080 --token <admin token>   # <data dir>/auth/bootstrap-admin-token
abstractgateway update --check          # what the next upgrade changes; `abstractgateway update` runs it (gateway 0.15.6+)
```

Container images are published for the gateway and the AbstractCore server:
`ghcr.io/lpalbou/abstractgateway:0.26.0` and `ghcr.io/lpalbou/abstractcore-server:2.41.0`.

For artifact and runtime-resource investigation, see
[Runtime artifacts and retrieval](docs/guide/runtime-artifacts.md).

### Agent sessions on the gateway

Every client (AbstractCode in the terminal and the browser, AbstractAssistant, your own app)
chats with agents through the same gateway rules:

- **One default agent workflow.** The gateway decides which workflow answers each agent interface
  (`agents.default_workflow.<interface>`; the shipped `basic-agent` for AbstractCode until you
  choose another). Clients list **Gateway default** first and follow a change at the next turn.
- **A workspace you can see, with built-in protection.** An agent works in its conversation's
  private folder on the gateway's computer; AbstractCode's **Files** tab and `/files` show its
  absolute path and preview its files. The admin chooses a posture (**Deny everything, allow
  listed workspaces** or **Allow everything, refuse listed workspaces**), one **Shared workspace**
  (always Read & write) and workspaces that are Read-only, Read & write or Refused; each account
  can only narrow them. Credential folders (`~/.ssh`, `~/.aws`, …) and the gateway's data folder
  are denied to every run.
- **Curated skills.** The skill shelf that ships with `abstractskill` is copied into the gateway's
  data folder at each start, without overwriting your edits (`skills.shelf` points elsewhere).
- **Live replies.** Watch answers as the model writes them: the gateway's
  `agents.streaming_default` plus a **Stream replies** choice in each client.
- **The Assistant, signed in for you.** **Open** in the gateway console starts the desktop
  Assistant already signed in; no token to type.
- **About everywhere.** Every app's About screen shows the framework identity and the versions
  the connected gateway runs (`GET /api/gateway/about`).
- **Clean model eject.** Ejecting a model frees it from the whole gateway process (MLX, GGUF,
  transformers, embeddings); the console shows the memory the process holds and how it was
  measured.

Each setting is available in the web console, the terminal console and `abstractgateway config`.
See [Agent sessions](docs/agent-sessions.md).

---

## Author once, run everywhere (AbstractFlow)

AbstractFlow lets you author complex agentic orchestration as portable `.flow` bundles:

1. Open the Flow Editor (the console's **Apps** page, or `npx @abstractframework/flow --gateway-url <url>`)
2. Build a workflow: LLM steps, tool steps, branching, loops, subflows
3. Export a `.flow` bundle into your own bundle directory and start the gateway with `--flows-dir <that directory>` (or publish it through the Gateway API)
4. Run it from any gateway-backed client (Observer, AbstractAssistant, Code Web UI, your app)

**AbstractAgent** provides ready-made agent patterns (ReAct, CodeAct, MemAct) that can be used inside flows or standalone. The workflows Gateway ships with are authored the same way — their editable sources are documented in [shipped workflow sources](https://github.com/lpalbou/AbstractFlow/blob/main/docs/shipped-workflow-sources.md).

---

## Monitor and schedule with AbstractObserver

- **Observe**: replay the full ledger of any run, or watch one live over SSE
- **Control**: cancel, resume, or inspect runs from the browser
- **Automate**: create and manage automations (Launch → Automate, the Automations page); they run on the gateway and survive restarts. See [Automations](docs/automations.md)

---

## Package map

The ecosystem, grouped by layer. Each name links to the package's repository.

### Foundation

| Package | What it is |
|---|---|
| [abstractcore](https://github.com/lpalbou/AbstractCore) | Unified LLM interface: 9+ providers, tools, structured output, media, embeddings, `/v1` server, capability plugins |
| [abstractsemantics](https://github.com/lpalbou/AbstractSemantics) | Central semantics registry (predicates + entity types) with JSON-Schema helpers |
| [abstractmemory](https://github.com/lpalbou/AbstractMemory) | Durable, append-only agent memory: usage-weighted graph + journal — recall, formation, consolidation (the entity mind engine) |

### Durable execution

| Package | What it is |
|---|---|
| [abstractruntime](https://github.com/lpalbou/AbstractRuntime) | Durable execution kernel: runs, effects, waits, append-only ledger, artifacts; the VisualFlow compiler (visual graphs → executable workflows); the entity identity lane (homes, chat/life/visit drivers) |
| [abstractagent](https://github.com/lpalbou/AbstractAgent) | Agent patterns (ReAct / CodeAct / MemAct) composing Runtime + Core |
| [abstractflow](https://github.com/lpalbou/AbstractFlow) | Visual workflow editor + portable `.flow` bundles — author once, run anywhere |

### Control plane

| Package | What it is |
|---|---|
| [abstractgateway](https://github.com/lpalbou/AbstractGateway) | Deployable control plane: durable runs over HTTP/SSE, scheduling + run commands (cancel/steer), workflow catalog, artifact/ledger serving, multi-user auth with per-user runtimes, the summoned-entity lifecycle (create / summon / visit / state / blueprint), and the operator consoles (web + TUI) |

### Multimodal capabilities

| Package | What it is |
|---|---|
| [abstractvoice](https://github.com/lpalbou/AbstractVoice) | Voice I/O (TTS / STT), local and remote backends |
| [abstractvision](https://github.com/lpalbou/AbstractVision) | Model-agnostic generative vision (images, optional video) |
| [abstractmusic](https://github.com/lpalbou/AbstractMusic) | Text-to-music / text-to-audio (Core capability plugin) |
| [abstract3d](https://github.com/lpalbou/Abstract3D) | Local-first 3D generation |
| [abstractcamera](https://github.com/lpalbou/AbstractCamera) | Camera control and capture tools |
| `abstractsound`, `abstractvideo`, `abstractspatial`, `abstractgeometry`, `abstractcognition` | Reserved capability packages (namespaces held; APIs landing incrementally) |

### Apps and clients

The gateway's web console and the five browser apps (Code Web UI, Flow Editor, Observer, Entity,
Continuum) adapt to phones, tablets and windows of any size: drawers below 1024 px, bottom-sheet
dialogs and touch-sized controls on phones.

| App | What it does | Install |
|---|---|---|
| [AbstractCode](https://github.com/lpalbou/AbstractCode) | Terminal agentic dev client (Rust, on the AbstractTUI engine) — durable sessions, tool approvals, the gateway's default workflow, workspace files, live replies | `cargo install abstractcode`, or a prebuilt binary from the [GitHub release](https://github.com/lpalbou/AbstractCode/releases) |
| [AbstractAssistant](https://github.com/lpalbou/AbstractAssistant) | macOS tray client, a browser app, and one app for iPhone and Apple Watch (pre-release through TestFlight) — gateway-native, follows the gateway's default workflow or your pick, live replies, voice support | `pip install abstractassistant`, or **Open** in the gateway console (starts it signed in); the browser app from the console's **Apps** page (served at `/apps/assistant-web/`), or `npx @abstractframework/assistant --gateway-url <url>` |
| [AbstractObserver](https://github.com/lpalbou/AbstractObserver) | Browser UI — monitor, control, and schedule gateway runs | the gateway console's **Apps** page (served at `/apps/observer/`), or `npx @abstractframework/observer --gateway-url <url>` |
| [AbstractEntity](https://github.com/lpalbou/AbstractEntity) | Summoned-entity manager — roster, blueprint (cognition map + editing), chat drawer, live replay | the gateway console's **Apps** page (served at `/apps/entity/`), or `npx @abstractframework/entity --gateway-url <url>` |
| [AbstractContinuum](https://github.com/lpalbou/AbstractContinuum) | Continuous iterative development and deployment console | the gateway console's **Apps** page (served at `/apps/continuum/`), or `npx @abstractframework/continuum --gateway-url <url>` |
| [AbstractNote](https://github.com/lpalbou/AbstractNote) | Notes on the gateway (alpha): capture text, files, photos and recordings, filed into a temporal knowledge graph you search by effort. Comes with every `abstractframework` profile; its web app installs from the console's **Apps** page | `pip install "abstractnote[gateway]"` next to a gateway installed without the framework, and `npx @abstractframework/note --gateway-url <url>` |
| **Gateway consoles** | Operator consoles for a running gateway: web at `/console` (sidebar groups Accounts, Work, Models and System; the **Setup** button; one Accounts table of users and entities), terminal via `abstractgateway-console` (the same setup guide and screens, Network and Apps included, for headless hosts) | built into `abstractgateway`; built by the installer, or `cargo install abstractgateway-console` |
| **Core consoles** | Consoles for AbstractCore: web at `/console` of `abstractcore serve`, terminal via `abstractcore-console` (config, Models, Engines) | built into `abstractcore`; `cargo install abstractcore-console` |
| **Code Web UI** | Browser client of AbstractCode (gateway-backed): workflow selector, Files tab, live replies | the gateway console's **Apps** page (served at `/apps/code/`), or `npx @abstractframework/code --gateway-url <url>` |
| **Flow Editor** | Visual workflow authoring in the browser | the gateway console's **Apps** page (served at `/apps/flow/`), or `npx @abstractframework/flow --gateway-url <url>` |

### Shared libraries

| Package | What it is |
|---|---|
| [abstracttui](https://github.com/lpalbou/AbstractTUI) | Rust terminal-UI engine built on fine-grained reactive signals |
| [AbstractAvatar](https://github.com/lpalbou/AbstractAvatar) | Shared procedural avatar generation with native and WebAssembly rendering; platforms own frame presentation and activity input |
| [abstractuic](https://github.com/lpalbou/AbstractUIC) | Reusable UI kit for framework clients (React components + Web Components): chat panel with live replies, the shared About dialog, the app-server proxy |
| [abstractskill](https://github.com/lpalbou/AbstractSkill) | Shared library for Agent Skills (`SKILL.md` folders: load, trust-gate, activate) and the curated skill shelf the gateway serves |

---

## Install the pinned ecosystem profile

### Light / Apple / GPU profiles

Choose how the framework runs based on your hardware and constraints. All profiles keep the same interfaces; they mainly change which **local inference stacks** are available.

**Light (default)** — endpoint-only inference (cloud APIs or local OpenAI-compatible servers), no in-process ML engine stacks:

```bash
pip install abstractframework
```

**Apple** — native Apple Silicon local stacks (MLX/Metal) in addition to endpoint providers:

```bash
pip install "abstractframework[apple]"
```

**GPU** — native GPU local stacks (CUDA/ROCm) in addition to endpoint providers:

```bash
pip install "abstractframework[gpu]"
```

| Profile | Command | Platforms | Python |
|---|---|---|---|
| Light | `pip install abstractframework` | macOS, Linux, Windows | 3.10–3.13 |
| Apple | `pip install "abstractframework[apple]"` | macOS 14+ on Apple Silicon | 3.10–3.13 (F5-TTS voice cloning needs 3.11+) |
| GPU | `pip install "abstractframework[gpu]"` | Linux with a CUDA or ROCm GPU; on Windows, use the one-line installer (a plain pip install gets PyPI's CPU-only PyTorch and no llama.cpp) | 3.10–3.13 (F5-TTS voice cloning needs 3.11+) |

### Release matrix (abstractframework 0.15.0)

The Python meta-package pins its component distributions with `==`. Browser apps and
shared npm libraries are listed separately; only apps are launchable. Rust tools retain
the dependency versions in their published lockfiles.

| Registry | Package | Version |
|---|---|---|
| PyPI | `abstractcore` | 2.41.0 |
| PyPI | `AbstractRuntime` | 0.22.1 |
| PyPI | `abstractagent` | 0.7.0 |
| PyPI | `abstractgateway` | 0.26.0 |
| PyPI | `abstractskill` | 0.3.13 |
| PyPI | `AbstractMemory` | 0.5.2 |
| PyPI | `abstractsemantics` | 0.0.5 |
| PyPI | `abstractvoice` | 0.21.1 |
| PyPI | `abstractvision` | 0.3.39 |
| PyPI | `abstractmusic` | 0.1.17 |
| PyPI | `abstract3d` | 0.3.2 |
| PyPI | `abstractassistant` | 0.20.0 |
| PyPI | `abstractcamera` | 0.2.1 |
| PyPI | `abstractavatar` | 0.2.0 |
| PyPI | `abstractnote` | 0.3.1 |
| npm app | `@abstractframework/flow` | 0.14.2 |
| npm app | `@abstractframework/code` | 0.16.4 |
| npm app | `@abstractframework/observer` | 0.14.0 |
| npm app | `@abstractframework/continuum` | 0.8.1 |
| npm app | `@abstractframework/entity` | 0.12.2 |
| npm app | `@abstractframework/note` | 0.3.1 |
| npm app | `@abstractframework/assistant` | 0.3.0 |
| npm library | `@abstractframework/app-server` | 0.1.13 |
| npm library | `@abstractframework/ui-kit` | 0.9.30 |
| npm library | `@abstractframework/panel-chat` | 0.9.15 |
| npm library | `@abstractframework/monitor-active-memory` | 0.2.2 |
| npm library | `@abstractframework/monitor-flow` | 0.1.10 |
| npm library | `@abstractframework/monitor-gpu` | 0.1.10 |
| npm library | `@abstractframework/monitor-memory` | 0.1.10 |
| crates.io | `abstractgateway-console` | 0.18.1 |
| crates.io | `abstractcore-console` | 0.8.1 |
| crates.io | `abstractcode` | 0.16.0 |
| crates.io | `abstracttui` | 0.10.0 |
| crates.io | `abstractavatar` | 0.2.0 |
| crates.io | `abstracttui-graph` | 0.9.0 |
| crates.io | `abstracttui-mermaid` | 0.9.0 |

Notes, Camera and the Python Avatar binding are included in the Python profile. Browser
apps and terminal tools install separately through npm and crates.io. Shared npm library
versions record this release matrix; they are not independent applications. On platforms
without a compatible Avatar wheel, installing its source distribution requires Rust 1.87+.

See [docs/install.md](docs/install.md) for the full install chooser, `uv`/venv guidance,
`abstractframework doctor`, and the generated installer manifest contract.

---

## For AI agents

Register the [AbstractFramework skill](https://raw.githubusercontent.com/lpalbou/AbstractFramework/main/skills/abstractframework/SKILL.md)
with your agent, or copy `skills/abstractframework/` into its skills directory
(`~/.codex/skills/` for Codex). It teaches profile selection, health checks and
routing to the pinned components' own guides. Load it before installing or diagnosing a profile.

## Documentation

| Page | What it covers |
|---|---|
| [docs/README.md](docs/README.md) | Documentation hub — pick your starting point |
| [docs/install.md](docs/install.md) | Light / Apple / GPU install chooser and first checks |
| [docs/getting-started.md](docs/getting-started.md) | Two entry points + first end-to-end run |
| [docs/agent-sessions.md](docs/agent-sessions.md) | Default agent workflow, the conversation workspace and its protection, skills, live replies, the Assistant hand-over |
| [docs/automations.md](docs/automations.md) | Automations: how they work (controller run, occurrences, independent vs growing context), creating and managing them from the Assistant, the Observer or a workflow, notifications, limits |
| [docs/events-and-attention.md](docs/events-and-attention.md) | Trigger connections (mailboxes, feeds, webhooks), your event stream, push to the watch and the iPhone, the Flow library and After the run |
| [docs/architecture.md](docs/architecture.md) | Component diagram, how a turn flows, the live-reply lane, app proxies, model eject, framework identity, durable execution primitives |
| [docs/configuration.md](docs/configuration.md) | Minimal config, where defaults live, Core vs Gateway |
| [docs/glossary.md](docs/glossary.md) | Shared terminology (run, ledger, effect, wait, bundle, …) |
| [docs/faq.md](docs/faq.md) | Common questions, comparisons, limits |
| [docs/troubleshooting.md](docs/troubleshooting.md) | Symptoms, checks and fixes for install, sign-in, network and provider problems |
| [docs/api.md](docs/api.md) | Meta-package API (pins, helpers, re-exports, `abstractframework doctor`) |
| [CHANGELOG.md](CHANGELOG.md) | Release history of the meta-package and its pins |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to work on this repository and propose changes |
| [SECURITY.md](SECURITY.md) | How to report a vulnerability |

---

## Developer setup (from source)

Clone all sibling repos and build everything in editable mode:

```bash
./scripts/clone.sh           # clone every sibling repository next to this one
./scripts/deps.sh            # dependency tiers: what builds and installs first, and why
source ./scripts/build.sh    # Python (editable, into .venv), npm and Rust builds, tier by tier
```

Keep the whole workspace in sync with `./scripts/status.sh` (git overview per tier; `--registry`
compares local versions with PyPI, npm and crates.io), `./scripts/pull.sh`, `./scripts/commit.sh`
and `./scripts/push.sh` (a dry run until you add `--yes`). See
[CONTRIBUTING.md](CONTRIBUTING.md) for every script and option.

Then configure providers and models in a console (`abstractcore serve` or
`abstractgateway serve`, then open the printed link), or from the terminal:

```bash
abstractcore --config    # interactive configuration wizard
abstractcore --install   # check every subsystem and download missing models and dependencies
```

---

## License

MIT. See [LICENSE](LICENSE). Credits: [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md). Community
expectations: [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
