# AbstractFramework

[![PyPI](https://img.shields.io/pypi/v/abstractframework.svg)](https://pypi.org/project/abstractframework/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**Write once. Generate everything.**

AbstractFramework is your own AI workspace. It runs AI agents, automations and creative tools on
your computer or your server, with the models you choose, local or cloud. You install it with one
line and use it from a browser, a terminal or a phone.

## Install

**macOS or Linux.** Open a terminal, paste this line and press Return:

```bash
curl -LsSf https://abstractframework.ai/install.sh | sh
```

**Windows 10 (22H2 or later) or Windows 11.** Open PowerShell, paste this line and press Enter:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://abstractframework.ai/install.ps1 | iex"
```

You need an internet connection and nothing else: no administrator password, and no Python or
Node.js to install first. Everything goes into your own user account.

### What happens next

1. The installer asks one question: start AbstractFramework when you log in? Press Return for yes.
2. After 2 to 15 minutes it says `AbstractFramework is ready.` and opens the console in your
   browser. You choose your administrator password there.
3. A short guide finds what your computer can run, installs a local engine (Ollama, LM Studio,
   MLX or llama.cpp) with one click, and downloads a model that fits your machine.
4. Open **Apps** in the console and start with **AbstractCode**: type what you want done.

From then on, AbstractFramework is at <http://127.0.0.1:8080/console>. Bookmark it.

Every step, the options, GPU machines, servers without a screen and what to do when a step fails
are in [Install](docs/install.md). If something does not work, see
[Troubleshooting](docs/troubleshooting.md).

## What you can do

- **Work with an agent on your own files.** AbstractCode reads, writes and runs commands in a
  workspace you choose, from the browser or the terminal. You decide which folders it may touch
  and which actions need your approval.
- **Use the models you want.** Run local models with Ollama, LM Studio, MLX or llama.cpp, or
  connect a cloud provider such as OpenAI, Anthropic or OpenRouter. The console shows the models
  that fit your machine and downloads or removes them for you.
- **Automate recurring work.** Run a workflow at a fixed interval, when an email arrives, or when
  you ask. Each run reads like a conversation, and results can reach you by email.
- **Never lose work.** Every run is recorded step by step. It survives a crash or a restart, you
  can pause, resume or replay it, and you can start on one device and continue on another.
- **Speak, listen and create.** Voice in and out is installed for you. Image, video and music
  generation use the same interface when your hardware or your provider supports them.
- **Build workflows without code.** Draw them in the AbstractFlow editor and run them from any
  app.
- **Share it safely.** Give other people their own account, each with their own data. The
  gateway listens on your computer only until you choose to open it to your network.

## The apps

Install, open and update every app from the console's **Apps** page.

| App | What it is for |
|---|---|
| [AbstractCode](https://github.com/lpalbou/AbstractCode) | An agent you chat with to get work done on your files. In the browser, and in the terminal as `abstractcode`. |
| [AbstractAssistant](https://github.com/lpalbou/AbstractAssistant) | A menu-bar assistant on macOS and a browser app. The iPhone and Apple Watch app is in pre-release. |
| [AbstractFlow](https://github.com/lpalbou/AbstractFlow) | A visual editor to build your own workflows. |
| [AbstractObserver](https://github.com/lpalbou/AbstractObserver) | Watch, control and schedule runs and automations. |
| [AbstractNote](https://github.com/lpalbou/AbstractNote) | Capture text, files, photos and recordings, then search them (alpha). |
| [AbstractEntity](https://github.com/lpalbou/AbstractEntity) | Create and manage persistent AI entities, and chat with them. |
| [AbstractContinuum](https://github.com/lpalbou/AbstractContinuum) | A console for continuous development and deployment work. |
| The console | Settings for everything: accounts, models, providers, apps, network access and updates. |

## Day to day

| To do this | Do that |
|---|---|
| Open the console | Go to <http://127.0.0.1:8080/console>. For a new sign-in link, run `abstractgateway claim --open`. |
| Update | In the console, open **Resources > Gateway > Version** and press **Check now**. Running the install line again does the same. Your settings and data are kept. |
| Add or remove a model | Open **Models** in the console. |
| Use it from your phone or another computer | Open the console's network settings, or run `abstractgateway network set lan`. See [Phones and tablets](docs/guide/deployment-iphone.md). |
| Run it on a Linux server | Follow [Deploy on a Linux server](docs/deploy-linux.md). |
| Remove it | Run `curl -LsSf https://abstractframework.ai/uninstall.sh \| sh`. It asks before deleting anything. For Windows, see [Remove AbstractFramework](docs/install.md#remove-abstractframework). |

## For developers

AbstractFramework is also a set of Python packages (Python 3.10 to 3.13). Install the whole
pinned set with one of three profiles:

```bash
pip install abstractframework              # light: cloud providers and local servers such as Ollama
pip install "abstractframework[apple]"     # adds the local engines of an Apple silicon Mac
pip install "abstractframework[gpu]"       # adds the local engines of an NVIDIA or AMD GPU machine
```

Two packages are useful on their own:

- **[AbstractCore](https://github.com/lpalbou/AbstractCore)** is one Python interface to every
  model provider, with tools, structured output, media and an OpenAI-compatible server.

  ```python
  from abstractcore import create_llm

  llm = create_llm("ollama", model="qwen3:4b-instruct")
  print(llm.generate("Explain durable execution in three bullets.").content)
  ```

- **[AbstractGateway](https://github.com/lpalbou/AbstractGateway)** is the server behind the
  console and the apps. It runs agents and workflows durably and exposes them over HTTP.

  ```bash
  pip install abstractgateway && abstractgateway serve
  ```

Start with [Getting started](docs/getting-started.md). The
[package map](docs/README.md#package-map-by-layer) describes every package,
[Architecture](docs/architecture.md) shows how they connect, and
[Versions in this release](docs/versions.md) lists what a release installs. To work on this
repository, see [CONTRIBUTING.md](CONTRIBUTING.md).

## Documentation

| Page | What it covers |
|---|---|
| [Install](docs/install.md) | Installing, upgrading and removing; GPU machines; servers; every option |
| [Getting started](docs/getting-started.md) | Your first run, with AbstractCore or with the gateway |
| [Troubleshooting](docs/troubleshooting.md) | Symptoms, checks and fixes |
| [FAQ](docs/faq.md) | Common questions and current limits |
| [Agent sessions](docs/agent-sessions.md) | How agents work in a conversation: workspaces and their protection, skills, live replies |
| [Automations](docs/automations.md) | Creating and managing automations |
| [Triggers, attention and push](docs/events-and-attention.md) | Mailboxes, feeds and webhooks that start work; alerts on your phone and watch |
| [Email integration](docs/guide/email-integration.md) | Connecting your mailbox, notifications by email, email tools for agents |
| [Configuration](docs/configuration.md) | Where settings live and how to change them |
| [Architecture](docs/architecture.md) | How the pieces fit together |
| [Glossary](docs/glossary.md) | The words used across the framework |
| [All documentation](docs/README.md) | The full index |

## What's new

The current release is **0.17.1**: the first page of AbstractCode after a gateway start or an update no
longer waits for the gateway's one-time work (it is done at the gateway's start), the conversation list
reads its counts instead of recounting them, and the gateway's log names every slow read.
See the [changelog](CHANGELOG.md#0171---2026-12-14) for what changed in each release.

## For AI agents

Register the [AbstractFramework skill](https://raw.githubusercontent.com/lpalbou/AbstractFramework/main/skills/abstractframework/SKILL.md)
with your agent, or copy `skills/abstractframework/` into its skills directory
(`~/.codex/skills/` for Codex). It teaches profile selection, health checks and routing to each
component's own guide. Load it before installing or diagnosing a profile.

## Project

MIT license: see [LICENSE](LICENSE). Credits: [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md).
Reporting a vulnerability: [SECURITY.md](SECURITY.md). Community expectations:
[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
