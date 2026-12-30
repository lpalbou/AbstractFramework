# Changelog

All notable changes to AbstractFramework will be documented in this file.

## [Unreleased]

## [0.17.1] - 2026-12-14

Pins **AbstractGateway 0.30.2**, **AbstractRuntime 0.27.0** and **AbstractCode web 0.18.2**; every other component
keeps its 0.17.0 version. The one-line installer and the gateway's **Update** install this set.

### Fixed

- **The first page after a gateway start or an update no longer waits for the gateway's one-time work.** The
  reads AbstractCode makes before its first message (workflows, tools, capabilities, policy, defaults) paid, on
  their first call, the loading of AbstractCore's tool plugins, the capability registry, the configuration manager
  and package metadata (1 to 3 s each on the measuring machine), and three of them ran whole on the gateway's
  event loop, so every other request waited for them. The gateway now does that work at its start and answers
  those reads from worker threads (AbstractGateway 0.30.2). Measured on test data: the seven reads of a first page
  in about 0.4 s, 0.4 to 0.5 s through the gateway's app proxy with every request of the page sent at once.
- **The conversation list reads each conversation's counts instead of recounting them** after every restart
  (AbstractRuntime 0.27.0 keeps them beside each history file; AbstractGateway 0.30.2 prepares them at start, in
  a separate low-priority process).
- **A slow read is named in the gateway's log at every log level**, with the time; the waiting window in
  AbstractCode names the reads still unanswered once a wait is long (AbstractCode web 0.18.2).


## [0.17.0] - 2026-12-14

Pins **AbstractGateway 0.30.1**, **AbstractAssistant 0.21.0**, **AbstractCode web 0.18.1** and its terminal client
**0.17.0**, **AbstractObserver 0.15.1**, **AbstractAssistant web 0.4.0** and the shared UI libraries
**ui-kit 0.9.34** and **panel-chat 0.9.19**; every other component keeps its 0.16.0 version. The one-line
installer and the gateway's **Update** install this set.

### Changed

- **Earlier errors are hidden in every chat, behind one line.** In AbstractCode, AbstractObserver and the
  Assistant web app, an error that is no longer the latest thing (on an automation's page, its earlier failed
  runs with their tasks) folds into one line at the top of the thread, "28 failed runs hidden, 6 new · Show".
  **Show** brings them back, **Hide** folds them again; the newest run always shows. The choice is remembered per
  account in the browser, hidden until you choose.
- **Go to the beginning or the latest message while you scroll.** Every chat shows two round buttons at the
  bottom right for a moment after a scroll, in a place that covers no text: the three web apps, the gateway
  console's Sandbox chat and the desktop Assistant (its conversation and an automation's runs). In the terminal
  client, **Home** and **End** do the same when the message box is empty.
- **A message that could not be sent stays in the conversation, with Retry.** It is shown as your message marked
  "Not sent" with the reason; **Retry** sends the same message once more, **Edit** puts it back in the message
  box, **Delete** removes it. It is still there after you open another conversation or an automation and come
  back. The gateway console's Sandbox chat does the same.
- **An automation reads the same in the three web apps**, and its runs keep most of the page: on a short window
  or a phone held sideways the header is one row with **Controls** and the message box is one line.


## [0.16.0] - 2026-12-13

Pins **AbstractGateway 0.30.0**, **AbstractCore 2.43.2**, **AbstractRuntime 0.26.0**, **AbstractVision 0.3.40**,
**AbstractMusic 0.3.0**, **AbstractCode web 0.17.2**, **AbstractFlow 0.14.3**, **AbstractObserver 0.14.1** and the
shared UI libraries **ui-kit 0.9.31** and **panel-chat 0.9.16**; every other component keeps its 0.15.0 version.
The one-line installer and the gateway's **Update** install this set.

### Changed

- **A page with many automations loads in a fraction of a second.** With about 120 automations of 100 to 200 runs
  each, AbstractCode took 14 to 28 s to load, even on a reload: the conversation list walked every automation
  run, the start reads queued behind it, and the automations list opened every automation's record. Measured on
  data of that shape: a reload takes 0.2 to 0.3 s for the whole page, the first load after a gateway restart
  about 3 s, and recording an event under a millisecond instead of 23 ms (AbstractGateway 0.29.0 and 0.30.0,
  AbstractRuntime 0.25.0 and 0.26.0, AbstractCode web 0.17.1 and 0.17.2).
- **The gateway answers lists from its run index** (`serve --run-index trusted` is the default). A run file changed
  outside the gateway (a hand edit, a restore into a running data folder) can show old values in a list for up
  to a minute (ten at most); opening the run always reads its file, and no run is lost.
  `serve --run-index verify` keeps the previous behaviour.
- **The gateway starts answering sooner after a restart** (AbstractGateway 0.28.0, AbstractCore 2.43.2,
  AbstractRuntime 0.24.1): workflow files that compiled before a restart are not compiled again until
  something uses them, and importing the tools no longer imports pandas. The first restart after an update
  compiles every workflow file once.
- **AbstractCode waits until it is ready** (web 0.17.0): after an update or a sign-in, a window with a spinning
  ring says what it is reading from the gateway, and a message is no longer refused with "Choose a workflow
  first." The sidebar's Conversations and Automations headers are a band again (web 0.17.1).
- **Music generation reaches every backend and model the installed plugins declare**, with their download state,
  in the gateway, the Flow editor's Generate Music node and AbstractMusic 0.3.0 (AbstractGateway 0.27.0,
  AbstractCore 2.43.0, AbstractRuntime 0.23.0 and 0.24.0, AbstractFlow 0.14.3). AbstractVision 0.3.40 adds FLUX.3
  Image Klein.
- **An admin can update the installed browser apps from any computer** (AbstractGateway 0.27.1).
- **The one-line install is the documented way to install.** The unsigned Mac package is no longer offered in
  the documentation.
- In the gateway's automations list, a row's `last_occurrence.notify` carries the title only; occurrence pages
  still serve the body (AbstractGateway 0.30.0).

### Added

- `GET /api/gateway/me/waits`: the questions and approvals waiting for the signed-in person, in one read
  (AbstractGateway 0.30.0). `GET /api/gateway/me` says whether the person's runtime is ready (0.28.0).

### Fixed

- A run folder that was copied, restored or moved is read again once, not at every start (AbstractRuntime
  0.24.1); a listing never waits 300 s behind a run-store scan that ended without an index (0.24.2).
- A bearer token's first check no longer stops the gateway for everyone else (AbstractGateway 0.28.0).

### Upgrading

- Run the one-line install again, or press **Update** in the gateway console. In split mode, restart the runner
  and the API process together.

## [0.15.0] - 2026-11-29

Pins **AbstractGateway 0.26.0**, **AbstractCore 2.41.0**, **AbstractRuntime 0.22.1**, **AbstractAgent 0.7.0**,
**AbstractAssistant 0.20.0** (web 0.3.0), **AbstractVision 0.3.39**, **AbstractObserver 0.14.0** and
**AbstractCode 0.16.0** (terminal client); every other component keeps its 0.14.5 version.

### Added

- **On the computer that runs the gateway, `abstractcode` works with nothing to set up.** A terminal there
  runs `abstractcode` and is signed in, as the gateway's admin account; nothing to paste, and it still works
  after the gateway restarts. To use your own account, `abstractcode login --account <name>` (your password is
  asked without being shown) or `abstractcode login --token <value>`; `abstractcode logout` ends it. In the
  console's Apps tab, "Open in Terminal" is there for every signed-in person and opens as that person.
- **Automations read like a chat and are edited with one form** in Observer and the Assistant (desktop and web):
  the trigger is the message, the result the answer; one header carries the parameters and the controls; the
  form changes the task, the schedule (including a given time of day), the provider, model and reasoning, the
  tools and the results.

### Changed

- **The console starts faster after a restart and shows when it is loading** (AbstractGateway 0.26.0). A workflow
  file is compiled once per gateway process instead of once per person; the Apps page draws at once and checks for
  updates afterwards; every tab and panel shows a loading ring until its data or an error replaces it.
- **Shell commands report failures truthfully** (AbstractCore 2.41.0). A failing command in a pipeline fails
  `execute_command` and `shell_exec` on macOS and Linux (`cargo build | grep error | head` used to report success
  when the build failed); `shell_exec` and `shell_write_stdin` return a structured result whose `rendered` field is
  the text they returned before.
- **A repeated failed tool call is refused with what happened** (AbstractAgent 0.7.0): the iteration it ran in, its
  error and the last line of its stderr; the model is warned before a turn is ended for repeating. The hook events
  `tool_failure_hint` and `tool_failure_hint_error` are removed.
- **AbstractVision 0.3.39** (from 0.3.36): MLX-Gen 0.40.4 on macOS (Bonsai image generation completes),
  image-to-image with a strength setting, masked and multi-reference edits, outpaint and reframe, video-to-video
  and video restoration (its own changelog lists them). AbstractCore 2.41.0 requires it.
- **A failure never turns an automation off.** A run that cannot start or fails is recorded as a failed run with
  its reason, and the automation tries again at its next scheduled time; one that stopped on an error comes back
  by itself. Only a person starts, pauses, stops or archives an automation.
- **The gateway's workflow folder is a parameter: `abstractgateway serve --flows-dir <folder>`** (optional). The
  gateway remembers the folder it uses for its data folder, so a workflow that exists is used whatever copy of
  the code runs. **Breaking:** the `ABSTRACTGATEWAY_FLOWS_DIR`, `ABSTRACTFRAMEWORK_WORKFLOWS_DIR` and
  `ABSTRACTFLOW_FLOWS_DIR` environment variables are no longer read.

### Removed

- **`abstractgateway apps tui-command`.** A terminal on the gateway's computer runs `abstractcode` directly.

### Security

- **"Open in Terminal" trusts nothing from the request** (AbstractGateway 0.25.0), and a terminal's sign-in stops
  working when its account is archived or disabled or its password or token changes.

### Fixed

- **Two runs of the same workflow no longer mix their values** (AbstractRuntime 0.22.1). Runs of one workflow
  ticking at the same moment could read each other's step outputs or stop with a false "Data edge cycle detected";
  a workflow's fixed values (a literal list, a schema) could be changed by one run for the next; a step that failed
  could be recorded as successful. A run's values now live with the run.
- **On Linux, a shell session survives a timed-out command** (AbstractCore 2.41.0). Since 2.40.0 the call after a
  timeout failed after 15 seconds and the session was closed with its working directory and environment.
- **The entity window never shows or saves another entity's values** (AbstractGateway 0.26.0). An answer arriving
  late from one entity's window could repaint the next one opened, and two settings were carried from one entity to
  the next.

## [0.14.5] - 2026-11-25

Pins **AbstractGateway 0.24.1**; every other component keeps its 0.14.4 version.

### Fixed

- **Update works on Windows from the gateway's tray, its web console, its terminal console and
  `abstractgateway update`.** Check for Updates answered "AbstractFramework X is available, but not from here"
  and asked for the PowerShell line, because Windows keeps a running program's files locked. The gateway now
  hands the update to its own PowerShell window: the checked `scripts/install.ps1` (sha256 shown in the
  confirmation) runs outside the gateway's processes, stops the gateway, updates everything and starts it again
  with start at login as it was, and the gateway that comes back says how it went. If the installer fails after
  stopping the gateway, the window starts the gateway again. An install older than 0.14.5 runs the older
  gateway, which still shows the PowerShell line: run the one-line install once, and later updates work from the
  tray.

## [0.14.4] - 2026-11-25

Pins **AbstractGateway 0.24.0**, **AbstractCore 2.39.0** and **AbstractRuntime 0.21.0**, with the npm
app **@abstractframework/code 0.16.4** (built on **@abstractframework/ui-kit 0.9.30**). The other
components keep their 0.14.3 versions. Every Python pin matches the exact pins of AbstractGateway
0.24.0, so the meta-package and the installers resolve to one set. The complete matrix is in the
[README](README.md#release-matrix-abstractframework-0144).

### Added

- **Windows: agents' shell commands run inside the command sandbox under every workspace setting.**
  With AbstractFramework 0.14.3 they ran sandboxed only for runs set to "Allow everything, refuse
  listed workspaces" with read & write by default; "Deny everything, allow listed workspaces" and a
  read-only default had their commands refused on Windows. Both now run confined: writes are limited
  to the read & write workspaces, the run's own folder and its temp folder (the registry included),
  and "Deny everything" also closes your user profile and the folders you own at the root of your
  drives outside the listed workspaces. Refused workspaces, the gateway's data folder and your
  credential folders stay closed under every setting. The gateway's command-sandbox line reads
  "Commands sandboxed: Windows restricted token" (state `sandboxed`, no longer `partial`). A drive that
  stores no permissions (exFAT, FAT) or a network share cannot be protected: each command's result
  and the console's tooltip name it as not protected, and a refused or read-only workspace there stops
  the command. Limits are listed in AbstractGateway's
  [security guide](https://github.com/lpalbou/AbstractGateway/blob/main/docs/security.md#on-windows):
  among them, under the two stricter settings Git Bash and other MSYS2 programs stop at start when a
  Git Bash window is already open in your session, and under every setting Windows' own `ssh-keygen`
  fails on the public key and Windows' built-in TLS (`curl.exe`, `Invoke-WebRequest`) is unavailable
  (AbstractGateway 0.24.0, AbstractCore 2.39.0, AbstractRuntime 0.21.0).
- **Rename a conversation in AbstractCode web.** The pencil **Rename** next to a conversation card's
  archive icon, or **F2** on a focused card, turns the name into a text box: **Enter** keeps the new
  name (at most 120 characters, one line), **Escape** or a click elsewhere keeps the old one, and an
  empty name brings back the first message. The gateway stores the name, so it is the same after a
  reload, in another browser and on another device; the sidebar, the chat header, **Archived · N** and
  search use it. A refusal brings the previous name back and is said under that card. The gateway
  serves it as `PUT /api/gateway/sessions/{session_id}/title` and `session_title` on
  `GET /api/gateway/runs`, and advertises `capabilities.session_titles`; with an older gateway no
  rename is offered (AbstractGateway 0.24.0, Code web 0.16.4, ui-kit 0.9.30). Characters that hide
  text or imitate another name (bidirectional controls, zero-width and other invisible characters) are
  removed. A names file the gateway cannot read never takes the conversation list down: the list and
  the search are served without names and say so (`session_titles_error`; the web app shows
  "Conversation names could not be loaded" once), and a damaged file is set aside and started again by
  the next rename. The terminal client, the Assistant and the Observer do not show the stored name yet.

### Changed

- **The Windows installer's summary describes the command sandbox in three tiers by gateway version**:
  every workspace setting from AbstractGateway 0.24.0, one setting with 0.23.x, refused before. With
  `-Print` on an existing install it now describes the version the plan would install, not the one
  already there. [docs/install.md](docs/install.md#windows) explains each tier.
- CI's Windows bootstrap smoke runs a command under each workspace setting the installed gateway
  sandboxes (all three when it reports `sandboxed`): a refused folder stays closed in each, and under
  the two write-limited settings a write outside the workspace fails while a write inside succeeds.

### Fixed

- **git runs in workspaces inside a refused folder on Windows**, where it stopped with "unable to get
  current working directory"; a folder can change its role between runs; a sandboxed command can no
  longer hold the launchers' lock and stop every later command; cloud file placeholders (OneDrive)
  inside a refused folder are refused (AbstractCore 2.39.0).
- **Archiving a conversation, or an account's first conversation list, no longer hangs the whole
  gateway when the account's data folder refuses new files** (a read-only folder, Windows Controlled
  Folder Access): it answers with an error at once and every other request keeps being served; two
  gateway processes on one data folder no longer lose each other's archive marks or names
  (AbstractGateway 0.24.0).

## [0.14.3] - 2026-11-24

Pins **AbstractGateway 0.23.0**, **AbstractCore 2.38.0** and **AbstractRuntime 0.20.0**, with the npm
app **@abstractframework/code 0.16.3** (built on **@abstractframework/ui-kit 0.9.29**). The other
components keep their 0.14.2 versions. Every Python pin matches the exact pins of AbstractGateway
0.23.0, so the meta-package and the installers resolve to one set. The complete matrix is in the
[README](README.md#release-matrix-abstractframework-0143).

### Added

- **Windows: agents' shell commands run inside a sandbox.** With the one-line installer's gateway,
  `execute_command` and the local helpers were refused on Windows ("Refused: no command sandbox on this
  host"). For runs set to "Allow everything, refuse listed workspaces" with read & write by default
  (how a fresh gateway is set), they now run inside a Windows sandbox: refused workspaces, the
  gateway's data folder and your credential folders are closed to the command, and a read-only
  workspace cannot be written. A run set to "Deny everything, allow listed workspaces", or to read-only
  by default, still has its commands refused on Windows, with that reason (AbstractGateway 0.23.0,
  AbstractCore 2.38.0, AbstractRuntime 0.20.0). The installer's summary says which applies.

### Changed

- **Pause stops everything until Resume**: while the gateway is paused, no model work leaves it, the
  entity sweeps, bridges and watchers wait, and an entity's own time freezes and continues the same
  day at Resume. Work in flight waits at its next model call instead of failing (AbstractGateway
  0.23.0, AbstractRuntime 0.20.0).
- Streamed native tool calls arrive once and complete, and a tool call the model did not finish is
  reported instead of being delivered with empty arguments (AbstractCore 2.37.0 and 2.38.0,
  AbstractRuntime 0.20.0).
- AbstractCode web says "Sign in to the gateway to manage automations." when your sign-in has ended,
  instead of "The gateway gave an unexpected answer" (Code web 0.16.3, ui-kit 0.9.29).
- **The Windows installer and the install guide describe the command sandbox by gateway version.**
  AbstractGateway 0.23.0 runs agents' shell commands inside a Windows sandbox for runs that allow
  everything and refuse listed workspaces; earlier versions refuse them on Windows. The installer's
  summary line says which applies to the gateway it installed, and
  [docs/install.md](docs/install.md#windows) explains both.

### Fixed

- **The Windows installer upgrades a gateway that was started at login.** With "start at login" on,
  Windows starts the gateway through its login launcher (`pythonw.exe ...\AbstractGateway.pyw`), whose
  command line does not contain `serve`. The installer did not recognise that process as this install's
  gateway and stopped with "port 8080 ... is already in use by another process", so the one-line
  upgrade could not run while the gateway was up. It recognises the launcher and identifies the gateway
  by its serve record, then stops, upgrades and restarts it as it does for a gateway started by `serve`.
  A program that is not this install's gateway on that port still stops the installer, as before. When
  start at login was turned on outside the installer, its messages say the gateway was started at
  login, not by hand.
- **An entity's own time runs on Windows**, and its Stop ends it there; an own-time status that cannot
  be read is shown as such and nothing is started over it (AbstractRuntime 0.20.0, AbstractGateway
  0.23.0).
- An idle entity with nothing new is no longer put to sleep every 24 hours (AbstractGateway 0.23.0).
- Windows: Quit from the tray stops the gateway at once and removes its icon (AbstractGateway 0.23.0).

## [0.14.2] - 2026-11-18

Pins **AbstractGateway 0.22.0**, **AbstractCore 2.36.0**, **AbstractRuntime 0.19.7** and
**AbstractAssistant 0.19.1**, with the npm apps **@abstractframework/code 0.16.2** and
**@abstractframework/assistant 0.2.2** (built on **@abstractframework/panel-chat 0.9.15**). The other
components keep their 0.14.1 versions; the crates.io record lists **abstracttui 0.10.0**,
**abstracttui-graph 0.9.0** and **abstracttui-mermaid 0.9.0**. Every Python pin matches the exact
pins of AbstractGateway 0.22.0, so the meta-package and the installers resolve to one set. The
complete matrix is in the [README](README.md#release-matrix-abstractframework-0142).

### Changed

- **A new gateway asks for its admin password first, on every OS.** The one-line installers open
  "Set up your gateway" for a gateway that has not been set up, and say so in the summary; a gateway
  that is already set up opens through a one-time sign-in link, as before.
- **AbstractCode's terminal client is signed in by the installers**: once the gateway is healthy,
  `abstractcode` works in a new terminal without a separate `abstractcode login` (install.sh does not
  do this for a named `--instance`). The admin token reaches AbstractCode through its environment,
  never the command line or the install log.
- Recommended NVIDIA text models follow the total GPU memory, text embeddings join the recommended
  starter set, and a provider's open circuit breaker names its cause (AbstractCore 2.36.0).
- Browser chat shows attached pictures as thumbnails (Code web 0.16.2, Assistant web 0.2.2).

### Added

- **Windows: an AbstractGateway icon on the desktop and in the Start menu.** `install.ps1` creates
  it once (`abstractgateway shortcut install`); it starts the gateway when it is not running and
  opens its console. A re-run does not bring back an icon you deleted.

### Fixed

- **Windows: uninstalling with `install.ps1` removes a gateway that is still running**, whether the
  installer or the login item started it, ends processes still running from the gateway's
  environment, finishes a removal that stopped halfway, and removes the desktop and Start-menu icons.
- When the installer cannot read the gateway's apps list, it shows the gateway's reason.
- Windows: the model host starts reliably, and a model host that does not answer no longer blocks
  the gateway (AbstractGateway 0.22.0); files can be saved while another thread reads them, and local
  image and video generation works (AbstractRuntime 0.19.7).
- Generated pictures, video and audio show again when a conversation is reopened (AbstractAssistant
  0.19.1).

## [0.14.1] - 2026-11-16

- The 0.14.1 candidate aligns the light, Apple and GPU component matrix with bounded HF
  discovery, Windows startup registration, cancellation-safe runtime publication and shared
  question-resolution notices. Browser apps use the released shared chat package; Entity 0.12.2
  also corrects its shipped guides to describe the current Detail and timeline controls.
- Assistant attachment-bearing mention retries preserve the attachment as a fresh durable turn.
  Apple source includes selective sleeping-gateway hints and automation-history safeguards;
  native app distribution is separate from the Python and browser releases.
- Profile inspection, package version listings and root CLI initialization read metadata without
  loading component configuration. Convenience Core SDK exports load only when requested.
- A package agent skill covers profile installation, doctor results, manifests and the pinned
  components' own operational guides.
- Gateway tray **Exit** stays stopped under the workspace supervisor. Crashes and watchdog
  failures still restart the gateway; a clean exit during startup cancels that launch.
- Local Python builds select Runtime and Agent's supported Apple/GPU extras and verify the
  completed dependency graph alongside import checks. The check covers the local packages and
  everything they depend on, and fails when pip replaced a checkout with a released version. A
  release pin a checkout has moved past, or a conflict between unrelated tools in the same
  virtualenv, is shown and does not stop the build. Intermediate editable updates no longer print
  conflicts against sibling packages still awaiting their update.
- A first local build with the Apple profile no longer stops at a dependency that PyPI ships only
  as source (`stable-diffusion-cpp-python`, `llama-cpp-python`): each is compiled with its own
  build tools, which needs a C/C++ compiler. Before, the build worked only where pip had already
  cached a prebuilt copy.
- A local build resolves the dependencies of all the checkouts together, once every checkout is
  installed. Installed package by package, the first packages took the newest pandas before pip
  had seen AbstractCore's `pandas<3`, and on a new machine pip then spent three hours moving
  versions and stopped with `resolution-too-deep`. `pip install "abstractframework[apple]"` was
  not affected: it has always been one resolution.

## [0.14.0] - 2026-11-11

Pins the 2026-11-10/11 release wave across the light, Apple and GPU profiles: **AbstractGateway 0.21.0**,
**AbstractCore 2.35.1**, **AbstractRuntime 0.19.5**, **AbstractMemory 0.5.1**, **AbstractAgent 0.6.1**,
**AbstractSkill 0.3.11**, **AbstractVoice 0.21.1**, **AbstractVision 0.3.36** and **AbstractAvatar 0.2.0**.
It also carries everything prepared as 0.13.1, which was never published. The complete Python, npm and
Rust matrix is in the [versioned README](https://github.com/lpalbou/AbstractFramework/blob/v0.14.0/README.md#release-matrix-abstractframework-0140).

### What this release is

- **Entities get a clear life**: five states (idle, visit, work, own time, sleep), own time only when you
  give it, a Stop that really stops, and visits that never fail.
- **Every memory gets a title and a summary** written by a model when it forms, and sleep repairs the
  older ones.
- **Sleep groups an entity's memories into topics**, which the entity can browse with its `topics` tool
  and the Entity app draws.
- **Bring any entity into a conversation with `@`** from Code, the Assistant and the Entity app, and see
  who answered.
- **Voice and vision are proven on Linux** (NVIDIA and processor-only); agents get 50 steps by default
  (was 20).

### Added during the night of 10–11 November

- **The GPU install works fully on a GPU machine.** A plain `pip install "abstractframework[gpu]"` runs
  GGUF models on the card: AbstractCore 2.35.1 installs llama.cpp's CUDA build itself at the first model
  load, once, with two console lines. A fresh Linux GPU install no longer breaks text-to-speech and image
  generation (AbstractVoice 0.21.1: one cuDNN family). Proven on an NVIDIA host with every capability:
  LLMs (GGUF and transformers), embeddings, speech both ways, image understanding and FLUX generation,
  music, plus vLLM on a Turing card.
- **Images run locally by default.** The vision command line defaults to FLUX.2 klein 4B in 8 bits on
  every platform (AbstractVision 0.3.36).
- **Withdrawing own time is final.** The turn in flight finishes, then nothing else runs; the app says
  "Own time withdrawn: he finishes what he is doing, then goes idle".
- **A visit without a word leaves nothing**: no memory, no count in the track record, no "met"; the app
  says "Nothing to keep: no words were shared."
- **The entity knows what it knows**: a short brief of its topics, written in its sleep, sits in its
  prompt and on the Card tab.
- **Watching an entity work**: the live activity panel shows each step, the memories recalled (with
  their topics), the tools and their arguments, and "step n of max"; the activity rows count the tools
  used and the files read and written per step.
- **Mentions inside your sentence**: an `@` mention of an entity is a chip in the text in Code (web and
  terminal), the Assistant and the Entity app, also in sent messages; a mentioned entity's pending
  answer shows as its own bubble.
- **Entity cards and the Topics panel**: Watch, Retry with the reason and Resume on every card; topics as
  tinted cards, hovering one lights its community, animated zoom, members grouped by type, a floatable
  panel.
- **Faster Code web start**: the conversations show after the first answer instead of nine in series.
- **A visit question you answer is marked resolved** in memory (AbstractRuntime 0.19.5).

### Added

- **The Assistant web app** (`@abstractframework/assistant` 0.2.0) joins the release's browser apps: the
  console's **Apps** page serves it at `/apps/assistant-web/`, `npx @abstractframework/assistant
  --gateway-url <url>` runs it on its own, and the installers bring an installed copy to this version
  like the other apps. The release lists it under the gateway's app id `assistant-web`, so an upgrade
  never touches the desktop Assistant (`abstractassistant`).
- **GPU voices on NVIDIA** in the installers (gpu profile on Linux and Windows, driver 580 or newer):
  AbstractVoice's `onnx-cuda` extra goes into the gateway's environment so Supertonic and Piper speak on
  the card; the summary's `GPU voices:` line says whether it is in place
  ([GPU voices on NVIDIA](docs/install.md#gpu-voices-on-nvidia)).

### Changed

- Both installers and the generated manifest use the 0.14.0 matrix below. Container images:
  `ghcr.io/lpalbou/abstractgateway:0.21.0` and `ghcr.io/lpalbou/abstractcore-server:2.35.1`.

| Package | 0.13.0 | 0.14.0 |
|---|---|---|
| `abstractgateway` (PyPI) | 0.20.1 | 0.21.0 |
| `abstractcore` (PyPI) | 2.34.0 | 2.35.1 |
| `AbstractRuntime` (PyPI) | 0.18.1 | 0.19.5 |
| `AbstractMemory` (PyPI) | 0.4.0 | 0.5.1 |
| `abstractagent` (PyPI) | 0.6.0 | 0.6.1 |
| `abstractskill` (PyPI) | 0.3.10 | 0.3.11 |
| `abstractvoice` (PyPI) | 0.20.0 | 0.21.1 |
| `abstractvision` (PyPI) | 0.3.34 | 0.3.36 |
| `abstractavatar` (PyPI and crates.io) | 0.1.1 | 0.2.0 |
| `abstractassistant` (PyPI) | 0.18.0 | 0.18.3 |
| `abstractnote` (PyPI) | 0.3.0 | 0.3.1 |
| `@abstractframework/flow` | 0.14.0 | 0.14.2 |
| `@abstractframework/code` | 0.15.0 | 0.16.0 |
| `@abstractframework/observer` | 0.12.0 | 0.13.0 |
| `@abstractframework/continuum` | 0.8.0 | 0.8.1 |
| `@abstractframework/entity` | 0.11.0 | 0.12.0 |
| `@abstractframework/note` | 0.3.0 | 0.3.1 |
| `@abstractframework/assistant` | (not listed) | 0.2.0 |
| `@abstractframework/ui-kit` | 0.9.14 | 0.9.28 |
| `@abstractframework/panel-chat` | 0.8.1 | 0.9.13 |
| `abstractgateway-console` (crates.io) | 0.18.0 | 0.18.1 |
| `abstractcode` (crates.io) | 0.14.0 | 0.15.0 |
| `abstracttui` (crates.io) | 0.7.1 | 0.8.0 |
| `abstracttui-graph`, `abstracttui-mermaid` (crates.io) | 0.6.0 | 0.7.0 |

Unchanged: `abstractsemantics` 0.0.5, `abstractmusic` 0.1.17, `abstract3d` 0.3.2, `abstractcamera` 0.2.1,
`abstractcore-console` 0.8.1, `@abstractframework/app-server` 0.1.13 and the four monitor libraries.

### Fixed

- [Install](docs/install.md) states the free disk space the installer checks for (about 8 GB for the
  apple profile, 12 GB for gpu, 1.5 GB for light) instead of "about 5 GB".

## [0.13.1] - 2026-11-07

Prepared but never published on PyPI: everything below ships in 0.14.0.

Pins AbstractGateway 0.20.2, AbstractAssistant 0.18.1, AbstractRuntime 0.18.2, AbstractVoice 0.20.1
and AbstractNote 0.3.1, and the browser apps Code 0.15.1, Entity 0.11.1, Observer 0.12.1 and Note 0.3.1
on the shared kit `@abstractframework/ui-kit` 0.9.15 / `panel-chat` 0.8.2. Every other component keeps
its 0.13.0 version. The complete matrix is in the [README](README.md#release-matrix-abstractframework-0131).

### What changes for you

- **Read aloud tells the truth.** In Code, Entity, Observer and the web console's Sandbox chat, an answer
  shows as speaking only while you can hear it. When the browser holds the sound back, the app says so, and Play resumes
  the same audio instead of preparing it again.
- **The desktop Assistant talks through its avatar.** The animated orb beside the message box is the voice
  control; its menu has checkable **Voice conversation**, **Microphone** and **Dictate into the message
  box** items that show their state. Transcription starts after about a second of silence, and a quiet
  microphone now moves the orb.
- **Notes takes dictation.** The Capture screen has a microphone when your gateway can transcribe speech,
  and says plainly when it cannot.
- **Code and Entity Avatar views:** talking stops a reply that is being read aloud; each reply and the live
  line have their own read-aloud button; Entity's cognitive readings stay with the reply on screen.
- **The gateway** answers voice-support checks without waiting for the other media checks, and its model
  worker no longer imports folders from the data directory.

### Fixed

- The README no longer says AbstractNote is outside the install profiles (it has been in every profile
  since 0.13.0).

## [0.13.0] - 2026-11-06

Pins the existing published component versions across the light, Apple and GPU profiles:
AbstractCore 2.34.0, AbstractRuntime 0.18.1, AbstractAgent 0.6.0, AbstractGateway 0.20.1,
AbstractAssistant 0.18.0, AbstractVoice 0.20.0 and AbstractSkill 0.3.10. The complete
Python, npm and Rust matrix is in the [README](README.md#release-matrix-abstractframework-0130).

### Added

- Exact Python pins for Notes 0.3.0, Camera 0.2.1 and Avatar 0.1.1.
- Notes in the browser app release list; shared npm libraries are recorded separately from launchable apps, alongside both TUI extension crates.
- Local CI commands and optional workspace freshness checks for contributors.

### Changed

- Both installers and the generated manifest use the same published component matrix.

### Fixed

- Choosing Quit in the desktop assistant leaves it stopped until explicitly reopened.
- Gateway supervision restarts a failed or watchdog-terminated process.
- Workspace pull summaries remain reliable for large updates and show the commits actually applied.

## [0.12.0] - 2026-11-02

Pins the 2026-11-02 release wave across the light, Apple and GPU profiles: **AbstractGateway 0.19.0**,
**AbstractCore 2.32.0**, **AbstractRuntime 0.16.0**, **AbstractAgent 0.5.0**, **AbstractAssistant 0.17.0**,
**AbstractSkill 0.3.4** and **AbstractVoice 0.19.5** (AbstractMemory 0.4.0, AbstractSemantics 0.0.5,
AbstractVision 0.3.34, AbstractMusic 0.1.17 and Abstract3D 0.3.2 unchanged). The installers and the install
manifest install gateway 0.19.0 and the npm apps **Flow 0.13.0**, **AbstractCode web 0.14.0**,
**Observer 0.11.0**, **Continuum 0.8.0** and **Entity 0.10.0**, and build **abstractgateway-console 0.17.0** and
**abstractcode 0.13.1** (crates.io). `CRATE_RELEASE_VERSIONS` also lists **abstractcore-console 0.8.1**,
**abstracttui 0.7.1** and, new, **abstractavatar 0.1.0**. Container images: `ghcr.io/lpalbou/abstractgateway:0.19.0`
and `ghcr.io/lpalbou/abstractcore-server:2.32.0`.

### Added

- **Decision models** (AbstractCore 2.32.0): text in, calibrated typed decisions out. `generate(text,
  output="decision", questions=...)` answers `choice`, `noul` (the probability a statement is true) and `score`
  questions with calibrated probabilities, over one abstraction: the Kev family, Lev and Laya locally (MLX,
  transformers or GGUF), OpenJev-style checkpoints through the same engine, hosted Jev through the `typesafe`
  provider and any System One-compatible host through `systemone`. `POST /v1/decisions` serves them from
  `abstractcore serve` and from the gateway (also `POST /api/gateway/runs/{run_id}/decisions`), AbstractRuntime
  0.16.0 runs a decision as a durable child run, and AbstractFlow 0.13.0 has a **Decision** node. The gateway's
  model library and the terminal console list decision models.
- **AbstractGateway 0.19.0** (it also ships the changes prepared as 0.18.0, which was not published): a fresh
  gateway is set up from a browser on any machine with an admin password and the six-word setup code
  (`abstractgateway claim --code`; the installer's summary prints it), and accounts sign in with a password or a
  token; the models run in a supervised model host process on every OS; voice streams send keep-alive lines during
  silence and record what they did in the audit log; dictation recordings stay out of conversation attachments;
  shared read receipts for conversations (`/api/gateway/me/session-reads`); the redesigned Models library,
  Resources page and tray menu; several self-contained gateway instances on one machine.
- **AbstractAssistant 0.17.0**: an optional activity avatar in the desktop app
  (`pip install "abstractassistant[avatar]"`), automations that open as the chat with a sectioned editor, tool
  approvals written as sentences, Off / Ask / Auto tool settings and named session tool grants; conversations and
  read marks stay synchronized across the desktop, web, iPhone and Apple Watch clients. Its web client (redesigned
  around the voice orb, with the Avatar conversation view) is built from source and is not on npm yet. The iPhone
  and Apple Watch app (pre-release through TestFlight) is delivered separately and stays at 0.16.0 in this release.
- **The browser apps share one look** (AbstractUIC: ui-kit 0.9.12, panel-chat 0.7.0): the rounded multiline
  composer, one account widget in the top bar, tool calls and approvals in words, and the Watch-style session and
  automation cards. **AbstractCode web 0.14.0** and **AbstractEntity 0.10.0** add the optional **Avatar**
  conversation view (public updates, corrections and question answers beside the chat; needs gateway 0.19.0);
  AbstractCode web also gets compact settings, shared unread markers and session cards. **Observer 0.11.0** and
  **Continuum 0.8.0** take the shared composer and account widget; the Observer, Entity and AbstractCode web no
  longer read a conversation's existing messages aloud when it opens. **Flow 0.13.0** adds the Decision node, the Ask User question policy and the flow's
  inputs on the Run window.
- **AbstractAvatar 0.1.0**, a new package: one Rust generator of procedural activity avatars (44 designs, seven
  activity states, audio level and gaze), published as the `abstractavatar` crate and a Python package, and
  compiled to WebAssembly for the browser apps. **abstracttui 0.7.1** gains a default-off `avatar` feature over it,
  plus host-owned chat components, live frame playback and a compact session card; the AbstractCode terminal
  client (**abstractcode 0.13.1**) uses it for six companion designs and groups Tools, Skills and MCP under one
  Tools menu.
- Released alongside, not part of the profiles: **AbstractNote 0.3.0** (`abstractnote` on PyPI and
  `@abstractframework/note` on npm; the web app follows runs through the replay view and has the Docs assistant,
  the account widget and the shared composer), `abstractavatar` 0.1.0 on PyPI (the `avatar` extra of
  AbstractAssistant), and `abstracttui-graph` / `abstracttui-mermaid` 0.6.0 and `abstractcamera` 0.2.1 (unchanged).
  `NPM_RELEASE_VERSIONS` lists the apps the installers and the gateway's Apps page install, so it does not list
  the notes app.

### Upgrade notes

- **A new gateway data folder starts unclaimed.** The first visit shows **Set up your gateway** (admin password +
  six-word setup code) instead of the sign-in form; the one-time link printed on the gateway's machine still signs
  you in without the code. A data folder that already has accounts keeps its sign-in form.
- **The model host runs as a child process on every OS** (gateway 0.19.0); `abstractgateway serve --model-host
  in-process` keeps the models in the gateway process.
- **Engine installs are admin-only**; there is no per-user switch any more.
- **Clients of the gateway's HTTP API** (your own apps): voice streams carry `keepalive` lines every 10 s of
  silence, the replay view has new message kinds (`public_update`, `guidance`, `question_outcome`,
  `retained_reply`) and recorded dictation is hidden from default artifact listings (`include_voice=true` shows
  it). Ignore unknown line and message kinds.
- **AbstractGateway 0.19.0 requires AbstractAgent 0.5.0**; mixing it with AbstractAgent 0.4.0 makes entity visits
  ignore their conversation settings without an error. Install the matrix together (the profiles pin it).
- **Apps on panel-chat 0.7.0** get the rounded multiline composer by default; `variant="legacy"`
  (`composerVariant="legacy"` on `WorkflowChat`) keeps the flat layout.

### Fixed

- **`install.sh --with-wheel PATH`: test a fix wheel without it being rolled back.** On the Linux test server,
  wheels of abstractcore / AbstractRuntime side-loaded with `uv pip install` sat under a uv tool receipt and an
  `uv-constraints.txt` that still pinned the release (abstractcore==2.31.0, AbstractRuntime==0.15.0), so the next
  `uv tool upgrade` or installer run put the old versions back. Each `--with-wheel` goes into `uv tool install --with`
  and its package leaves the constraints, so both record what is installed. Refused with a What-to-do line: a non-wheel, a
  missing file, the gateway (use `--from`), abstractvoice (installs with its extras), a package outside the matrix. The
  flag is per run: a later run without it installs the release versions again (by design).
- **The installer never leaves a gateway running outside systemd** (backlog 1109, numbered 1072 until 2026-11-03): a background start on Linux first
  turns off a systemd user unit of the same gateway (it would start at the next login and fight for the port), and
  `--server` stops with the cause when the gateway service cannot be registered instead of starting the gateway in
  the background (OVH 2026-10-28: the unit gave up and the gateway that answered was supervised by nothing).

### Changed

- **llama.cpp 0.3.36 on Linux and Windows** (`AF_LLAMA_CPU_PIN` / `$AfLlamaCpuPin`, every profile; the CUDA and Vulkan
  builds of the gpu profile follow the same pin): its llama.cpp (0c1e5709) knows `spark2_5` (XHToken/Spark-X2.6-4B,
  refused by 0.3.35) and every architecture of the catalog's 86 GGUF repos. cpu and cu125 0.3.36 wheels pass their zip
  CRC. Apple Silicon stays on Metal 0.3.28: the 0.3.36 Metal wheel fails its CRC (`lib/cmake/ggml/ggml-config.cmake`)
  like 0.3.32-0.3.35, so a Mac gets the newest architectures only through a source build (`--full`).
- **CI checks that a fresh Windows install resolves and imports the pinned llama.cpp** (`$AfLlamaCpuPin`, like the
  existing Unix step for `AF_LLAMA_CPU_PIN` / `AF_LLAMA_METAL_PIN`), so a version bump can never break a fresh install
  silently. Checked by hand on this Mac (clean venv): llama-cpp-python 0.3.28 from the Metal index installs, imports,
  GPU offload on. Backlog 1076 (proposed): model scheduling and memory management, the options and trade-offs.

## [0.11.18] - 2026-10-28

Pins the fix releases of the closing pass: **AbstractGateway 0.17.2** (app manager installs the release
matrix's app versions, `network status` auth wording, llama.cpp card copy, a typed answer when the default voice
weights are missing; 0.17.1 before it), **AbstractAssistant 0.16.5** (desktop voice override honoured, readable
attachment labels, automations as a conversation, voice playback states, web assistant on the replay view),
**AbstractRuntime 0.15.1**, **AbstractVoice 0.19.3**, and the apps on ui-kit 0.9.5 / panel-chat 0.6.3:
**Flow 0.12.1**, **AbstractCode web 0.13.2**, **Observer 0.10.2**, **Entity 0.9.2**, **Continuum 0.7.5**. Also:
ADR-0043 (readable labels in end-user interfaces), the Linux server deployment guide (`docs/deploy-linux.md`)
and the installer fixes from the fresh-Linux test (uninstaller removes the service it enabled, lingering and
driver prerequisites, skipped parts named). Every other pin is unchanged from 0.11.17.

## [0.11.17] - 2026-10-28

Thin clients render from the replay view: **Observer 0.10.0**, **AbstractCode web 0.13.0**, **Entity 0.9.0**,
and AbstractAssistant desktop and web (**AbstractAssistant 0.16.1**, in place of 0.15.0) read the gateway's
reconstruction of a run (`GET /runs/{id}/view`, AbstractGateway 0.17.0) instead of folding ledgers themselves;
**Continuum 0.7.2**. The AbstractCode terminal client (crates.io `abstractcode` **0.12.0**) draws its chrome with
**abstracttui 0.7.0** (was 0.6.0). The installers, the install manifest, `NPM_RELEASE_VERSIONS` and
`CRATE_RELEASE_VERSIONS` install them; every other Python pin is unchanged from 0.11.16. AbstractNote web is
unchanged here: its 0.3.0 is merged but not yet on npm (the publish is blocked), and the root does not pin it.

## [0.11.16] - 2026-10-28

Pins **AbstractFlow 0.11.0** (npm `@abstractframework/flow`; the automations-first editor, triggers, mail nodes,
*After the run*) and the **AbstractCode terminal crate 0.11.0** (crates.io `abstractcode`) in place of 0.10.1 and
0.10.0: the installers, the install manifest, `NPM_RELEASE_VERSIONS` and `CRATE_RELEASE_VERSIONS` install them.
Every Python pin is unchanged from 0.11.15.

## [0.11.15] - 2026-10-28

Pins the 2026-10-27/28 release wave (backlog 1055) across the light, Apple and GPU profiles:
**AbstractCore 2.31.0**, **AbstractRuntime 0.15.0**, **AbstractAgent 0.4.0**, **AbstractGateway 0.17.0**,
**AbstractMemory 0.4.0**, **AbstractVoice 0.19.2**, **AbstractAssistant 0.15.0** and **AbstractSkill 0.3.3**
(AbstractSemantics 0.0.5, AbstractVision 0.3.34, AbstractMusic 0.1.17 and Abstract3D 0.3.2 unchanged). The installers
and the install manifest install gateway 0.17.0 and the npm apps **AbstractCode web 0.12.0**, **Observer 0.9.0**,
**Entity 0.8.0** and **Continuum 0.7.1**; container images `ghcr.io/lpalbou/abstractgateway:0.17.0` and
`ghcr.io/lpalbou/abstractcore-server:2.31.0`. AbstractAgent moves to 0.4.0 because gateway 0.17.0 requires it.

### Upgrade notes (one-way)

- **AbstractMemory 0.4.0 migrates a memory home on first write**: a SQLite home's JSON-text vectors are rewritten as
  float32 BLOBs, and graph homes gain four tables (`memg_revisions`, `memg_provenance`, `memg_derivations`,
  `memg_history`). A 0.3.x reader then finds no vectors. Back up the data folder before upgrading if you may need to
  roll back to 0.11.14.
- **AbstractRuntime 0.15.0** writes a `ledger_<run_id>.idx` row index beside each JSON-file ledger; older readers
  ignore it.
- **`/kg/query` is owner-scoped for non-admins** (gateway 0.17.0): a client that read another principal's
  `owner_id` or `all_owners` now gets only its own owners.

### The wave

- **Voice library and personal voices**: the gateway lists the languages each voice engine accepts and the cloned
  voices, and with user accounts each account keeps the voices it clones or designs in its own store; the shared
  voice picker and Create a voice reach the console, Code, Entity and the desktop Assistant (voices grouped by whose
  they are). AbstractVoice 0.19.2 keeps clones listed when a TTS model is selected and lists the cloning checkpoints;
  AbstractCore 2.31.0 takes the clone language over HTTP.
- **Session tool policy** (backlog 1061): "approve all" / "approve this kind" / "deny" for a conversation is held by
  the gateway (`/api/gateway/sessions/{session_id}/tool-policy`), clamped to the account's authorized tools and read
  by the runtime before any wait: an approved call runs with no approval gate flashing in any app, and each decision
  is an `abstract.tool_policy_decision` ledger record. Runtime 0.14.0+, gateway 0.16.0+, panel-chat 0.5.0, desktop
  Assistant 0.15.0; the iPhone/watch and AbstractCode still use their local grants.
- **Replay view**: one replayable ledger (runtime reducer, durable per-run `seq`, `LedgerStore.get_record`) and the
  gateway's replay view routes that every thin client builds on.
- **Memory graph consolidation**: `abstractmemory.graph` is the one write path of a mind (revisions, provenance,
  history, `narrow_assertion`, the `merged` closure kind); the runtime reaches it through its memory facade
  (`MEMORY_REVISE`, provenance stamping) and the gateway through new memory graph routes. AbstractNote 0.2.0 (statements
  that say where they came from) builds on it; it is not pinned by the root (an optional gateway seam).
- **Prefix-cache reuse**: AbstractCore 2.31.0 places the MLX prefix-cache snapshot before per-call system riders, so a
  tool loop with attachments restores the cached prefix instead of re-prefilling the conversation at every call;
  AbstractAgent 0.4.0 keeps the loop prompts' prefix byte-stable (iteration counters and scratchpad out of the cached
  system prompt, byte-stable turn grounding).
- **UI kit consolidation**: ui-kit 0.9.2 and panel-chat 0.5.0 (AbstractUIC 0.7.x) carry the shared chat, approvals,
  voice and session-policy primitives the apps now compose.
- **App releases**: AbstractCode web 0.12.0, Observer 0.9.0, Entity 0.8.0, Continuum 0.7.1, desktop Assistant 0.15.0.
- **Events, triggers and attention** (2026-10-25/26 rounds, built before this wave and first pinned here). User
  guide: [Triggers, attention and push](docs/events-and-attention.md).

Not in this release: `@abstractframework/note` 0.2.0 (its npm publish failed; the Python package is on PyPI),
`@abstractframework/flow` 0.11.0 and the `abstractcode` 0.11.0 crate (not published; the root keeps Flow 0.10.1 and
the crate 0.10.0). The iPhone and Apple Watch app 0.16.0 ships separately through TestFlight.

- **Triggers native to the runtime**: per-user connections (a mailbox, a feed, a webhook) registered once
  on the gateway's Triggers page and reused by name; CloudEvents-shaped envelopes; feed (RSS/Atom) and
  signed webhook sources beside schedules and mail; several read-only mailboxes per user with Google or
  Microsoft sign-in and address-first autodiscovery; a connection fetches only while an automation uses it.
- **Attention stream**: one per-user event stream (run pointers, trigger events, wakes, attention items,
  human waits, notifications) with catch-up and SSE routes and named channels; the gateway tray, the
  Assistant desktop, the watch, the iPhone and Code follow it, with one notification per Mac.
- **Reminders and wakes**: an agent schedules a later run in its own session (`schedule_run`), with at
  most its own tools; a reminder notifies by default.
- **Flow**: "+" asks what starts the flow; triggered flows open with typed start and end pins only; Turn it
  on; Run as if triggered with real sampled data; an Email type with deterministic Mail nodes (search,
  get, mark, flag, label, move, delete, send, reply, forward, attachment) and Publish to channel.
- **Observer and console**: triggers in words everywhere; My email as tabs; a one-field Add-mailbox form.
- **Evening round (2026-10-25)**: a mailbox's access is an explicit choice, Read only (default) or Read and
  write (change and send; sending also needs the outgoing server), with a switch on each mailbox row and a
  `PUT /me/email/accounts/{id}/access` route, two plain refusals in the mail verbs, web and terminal console
  parity; Flow warns when a loop's body ends at On Flow End (the run would stop after the first item) with a
  one-click "Fix the loop", offers Break Email from an Email pin drop and ForEach from a list pin drop.
- **Late round (2026-10-25)**: Flow Library by what starts a flow (Chat / Triggered / Other; schedules are set
  in Observer and the Assistant, not in Flow), folded nodes show only their wired pins, New/Open/Save in colour
  with a readable Save state; a catalogue of well-known open feeds (27, verified live, editable copy in the
  data dir) in the console's New connection; RSS 1.0 (RDF) feeds parse; Apple push for the watch and the
  phone on the gateway side (device routes, dispatcher with a SQLite outbox,
  `abstractgateway push-relay` with fixed localized messages; backlog 1049); ADR-0040 (critical workflows
  live in the Flow library, agents draft, the operator publishes); backlog 1051–1053.
- **2026-10-26 round**: ADR-0041 (no hidden effects after a flow): On Flow End records `response`,
  `success` and `note`, **Notify me** chooses whom and where (tray, watch, phone, email, console), the
  older `notify` pin is a labelled compatibility path, and every run answers **After the run**
  (`GET /api/gateway/runs/{run_id}/after`, in Flow and the Observer). Push: the forwarder is one admin
  setting (Built-in, Off or Your own forwarder; the built-in one is not live yet), the console lists
  your devices, a recently registered watch takes an alert before the iPhone, and the packaged topics
  are the merged app's ids. AbstractAssistant for iPhone and Apple Watch is one app (0.16.0): the
  iPhone app carries the watch app, one sign-in in the Keychain shared through the app group,
  notification service extensions that read each push's event from your gateway. The gateway under
  load (backlog 1054): run listings from an in-memory index (shadow-checked by default), bounded work
  pools, account services built off the event loop, garbage-collector tuning, a CI load test on
  10,000 runs and 100,000 artifacts, and the API and the runs in two processes as an opt-in (split
  mode).
- Live test on the operator's gateway: a Gmail message → inbox → automation → local-model judgement →
  attention → tray, console and email (`untracked/roadmap/FINAL.md`).

## [0.11.6] - 2026-10-18

Pins **AbstractGateway 0.15.4** across the light, Apple and GPU profiles: a cold first start no longer
exits on the gateway's event-loop watchdog while a signed-in caller's service is built (a fresh
install's first minute; a background-started gateway stayed down), on top of 0.15.3's Windows fixes
(local engines, console windows, the desktop Assistant without a console window) and vision catalog
entries for OpenAI-compatible endpoints that serve image models. With it, **AbstractRuntime 0.10.3**
(endpoint image routes run in process), **AbstractCore 2.26.3** and **AbstractVision 0.3.34**. Other
package pins are unchanged.

## [0.11.14] - 2026-10-19

Pins **AbstractGateway 0.15.11** and **AbstractMemory 0.3.1** across the light, Apple and GPU
profiles. Other package pins are unchanged from 0.11.13.

- The gateway carries an optional seam for AbstractNote (a notebook of your own notes as a temporal
  knowledge graph, a separate package): when `abstractnote` is installed in the gateway's environment,
  its tools are bound per plane next to the skills, its `/api/gateway/note` routes answer behind the
  gateway sign-in and its workflows load in every plane; the console's Apps page lists the Note app.
  Without the package the gateway behaves as before.
- AbstractMemory's SQLite and in-memory stores can close an assertion in place (`close_assertion`),
  which a superseded claim needs; nothing else changes for callers.
- The `abstractnote` checkout is ignored by the root repository like the other sibling packages.
- Who is affected: everyone upgrading; `abstractgateway update` shows this and runs it.

## [0.11.13] - 2026-10-19

Pins **AbstractGateway 0.15.10** and **abstractassistant 0.14.3** across the light, Apple and GPU
profiles. Other package pins are unchanged from 0.11.12.

- The built-in Assistant orchestrator (revision 8, shipped in the gateway as bundle 0.0.15 and
  republished by the desktop Assistant on its next launch): the routing decision no longer reads or
  appends the conversation's turns, and a request for a spoken reading of a named passage or scene
  routes to the voice route, never to audio generation.
- ADR-0039: loading states in the clients (a spinner until a read answers, an error only once every
  try has failed).
- Who is affected: everyone upgrading; `abstractgateway update` shows this and runs it.

## [0.11.12] - 2026-10-19

Pins **AbstractGateway 0.15.9** across the light, Apple and GPU profiles. Other package pins are
unchanged from 0.11.11.

- Notification emails are written for the person who receives them: one AbstractFramework layout for
  every notice, a subject that names the workflow or entity (never a node id), the context (who
  started it and when), what is asked (each tool call with its label and its whole arguments, or the
  question and its choices), an **Open in the console** button to the exact run and an **Open in
  AbstractCode** button when the run has a session, a plain-text twin, and one email per wait instead
  of one per retry. Answering from the email itself is backlog 1028.
- Who is affected: everyone with email notifications on; `abstractgateway update` shows this and runs it.

## [0.11.11] - 2026-10-18

Pins **AbstractGateway 0.15.8** across the light, Apple and GPU profiles. Other package pins are
unchanged from 0.11.10.

- Web console: a connected mailbox can be reconfigured in place (**Configure** next to Test and
  Disconnect; a failed update keeps the existing connection; passwords and secrets are never shown).
  A Google or Microsoft sign-in cancelled while its approval was pending can no longer replace the
  mailbox afterwards. The test notification carries a console link, a security notice and an HTML
  part. Sign-in pages accept the account's registered email in place of the account id.
- Entities carry an appearance for client apps (orb colour and shape), set at creation or through
  `PUT /api/gateway/entities/{name}/appearance` by an admin or the entity's creator.
- Who is affected: everyone upgrading; `abstractgateway update` shows exactly this and runs it.

## [0.11.10] - 2026-10-18

Pins **AbstractGateway 0.15.7**, **AbstractRuntime 0.10.6**, **abstractassistant 0.14.2**,
**abstractskill 0.3.1** and the npm app **flow 0.10.1** across the light, Apple and GPU profiles.
Other package pins are unchanged from 0.11.9.

- Conversation search: `GET /api/gateway/sessions/search` finds your own conversations by words in
  the question, the answer or the media they produced or received (a per-plane index the gateway
  builds on first search and keeps current; exact matches first, a fuzzy pass when nothing matches).
  The Apple Watch and the consoles use it.
- Automations keep durable named tool policies; conversations record tool approvals and answer
  metrics; the built-in Assistant orchestrator ships as bundle 0.0.13 with a voice mode (ask for a
  spoken answer and get a recording) and a router that follows the run's text route. The desktop
  Assistant 0.14.2 carries the same workflow.
- Flow: releasing a wire dragged from a boolean output on empty canvas offers If/Else first.
- Who is affected: everyone upgrading; `abstractgateway update` (0.15.6 and later) shows exactly this
  and runs the upgrade.

## [0.11.9] - 2026-10-18

Pins **AbstractGateway 0.15.6** across the light, Apple and GPU profiles. Other package pins are
unchanged from 0.11.8.

- `abstractgateway update` upgrades an installer install from a terminal: it previews every package
  whose version changes and the release notes in between, asks once, then runs the same installer as
  the one-line command and restarts the gateway; `--check` only reports (exit 10 when an update
  exists). `abstractgateway console` opens the terminal console signed in. Both also work as
  `--update` and `--console`. See [Upgrade](docs/install.md#upgrade).
- Who is affected: anyone running a gateway installed by the one-line installer; a gateway run from a
  source checkout or a container is told how to upgrade instead.

## [0.11.8] - 2026-10-18

Pins **AbstractGateway 0.15.5** and **AbstractRuntime 0.10.5** across the light, Apple and GPU
profiles (0.10.5 is 0.10.4's fix with the pooled client's wiring done in one place, after an
adversarial review). Other package pins are unchanged from 0.11.7.

- Image generation routed to a provider endpoint profile (an OpenAI-compatible relay chosen as the
  image route, in the console's sandbox or a workflow) reaches that endpoint with its stored
  credential, in process. Before this, the runtime's call handler rewrote the route's `endpoint:<id>`
  provider into a bare provider family before the media client saw it, and the generation failed
  asking for a base URL the gateway already held. Nothing in the gateway asks for a URL or key that
  is already configured.
- Who is affected: anyone whose image (or video, or voice) route is set to a gateway endpoint
  profile. Upgrade with the one-line installer; a gateway started from a checkout must be restarted
  on the new packages.

## [0.11.7] - 2026-10-18

Pins **AbstractGateway 0.15.4** across the light, Apple and GPU profiles: a cold first start no longer
exits on the gateway's event-loop watchdog while a signed-in caller's service is built (a fresh
install's first minute; a background-started gateway stayed down). Other package pins are unchanged
from 0.11.6.

- The browser-apps step of `install.sh` and `install.ps1` no longer decides on one health request. A
  gateway that is slow to answer right after its start (it loads its engines) or still says it is
  starting is waited for, up to 60 s, before the apps are brought to this release's versions; only
  a port with nothing listening (`--no-start` with the gateway stopped) sends the versions to
  `<data dir>/apps-upgrade.pending` for the gateway's next start. Before this, a slow first answer
  deferred the app updates to the next gateway restart without saying so in red.
- The installers check that the gateway is still answering before the closing summary: a gateway
  that stopped after its health check is reported in red with its log and incident folder, never as
  "ready".
- Who is affected: anyone running the one-line installers; most visibly fresh installs on machines
  where the gateway's first start is slow.

## [0.11.5] - 2026-10-18

Pins **AbstractGateway 0.15.2** across the light, Apple and GPU profiles: the gateway stops browser apps
left running by a previous gateway run and starts the installed version, at start and on every launch or
update, and its systemd user unit stops its children with it. Pins **AbstractVoice 0.15.2**: read aloud
speaks whole sentences in one language per reply, without a pause after the first words (0.15.1: the
voice command-line tools write piped output on Windows). Other package pins are unchanged.

Installer fix: an app left running by a previous gateway run no longer keeps an older version on its
port across upgrades.

- `install.sh` and `install.ps1` tell a leftover of a previous gateway run — an "external" copy whose
  process runs a program under `<data dir>/apps/`, which only the gateway puts there — from a copy
  started elsewhere. The leftover is stopped (its command line checked before each signal; SIGTERM,
  then SIGKILL after 20 s) and the updated install is started with `abstractgateway apps launch`;
  the summary's Apps line says `leftover of a previous gateway run (<version>, pid <pid>) stopped;
  <app> <version> started`. A copy that is not provably this install's is left alone and listed as
  `a copy not started by this gateway` with what was checked, never as "started outside the gateway".
- The summary's closing line for app failures now says what to do for the apps (run the command on
  their line, then `abstractgateway apps list`), instead of advising a re-run once the network has
  caught up. See [Upgrade the apps](docs/install.md#upgrade-the-apps).
- Who is affected: anyone upgrading with the one-line installers whose gateway runs the browser apps;
  most visibly Linux servers where the gateway runs as a `systemd --user` service. Gateways from
  0.15.2 on stop such leftovers themselves at start and on every launch or update; the installer's
  stop covers earlier gateways.

## [0.11.4] - 2026-10-17

Installer fix: upgrades keep the browser apps on the release. Package pins are unchanged from 0.11.3
(AbstractGateway 0.15.1 across the light, Apple and GPU profiles).

- Re-running `install.sh` or `install.ps1` brings every browser app the gateway has installed (Flow,
  Code, Observer, Continuum, Entity) to this release's version in every case the step covers: it
  starts once the gateway's boot is over, waits up to 90 s for an app the gateway is still starting,
  and signs its `abstractgateway apps` calls with the data dir's token passed as a parameter, so an
  `ABSTRACTGATEWAY_AUTH_TOKEN` set in your shell for another gateway no longer makes the step fail.
- A copy of an app running outside the gateway on the app's port no longer hides the gateway's own
  install: the install is updated, the summary's Apps line names the outside copy (`RUNNING: a copy
  started outside the gateway, <version> on port <port> (pid <pid>)`), and a copy not at this release's
  version is listed in red with the pid to stop. See [Upgrade the apps](docs/install.md#upgrade-the-apps).
- Who is affected: anyone upgrading with the one-line installers (`curl -LsSf https://abstractframework.ai/install.sh | sh`,
  `powershell -ExecutionPolicy ByPass -c "irm https://abstractframework.ai/install.ps1 | iex"`). A fresh
  `pip install abstractframework==0.11.4` resolves the same packages as 0.11.3.

## [0.11.3] - 2026-10-17

Pins **AbstractGateway 0.15.1** across the light, Apple and GPU profiles. Other package pins are unchanged.

- Admin-configured provider endpoints are shared by default with human users and entities. New accounts can run workflows using the gateway's default endpoint without supplying their own provider URL or key. Existing root connections are inherited automatically.
- Bootstrap installers and the generated install manifest select Gateway 0.15.1.

## [0.11.2] - 2026-10-17

Hold to talk in the Assistant — pins abstractassistant 0.14.0; every other package unchanged from 0.11.1.

- **AbstractAssistant 0.14.0**: the composer has one microphone button. Hold it while you speak and release it: the gateway transcribes the recording and the words are sent as your next message. A short tap records nothing. The hands-free voice conversation starts from ⌘⇧V, the microphone's right-click menu or the tray menu.

## [0.11.1] - 2026-10-16

Fast listings, task cards, standard-library imports in Code nodes and the Code assistant — pins AbstractRuntime 0.10.2, abstractgateway 0.15.0, the npm observer 0.8.0 and the npm flow 0.10.0; every other package unchanged from 0.11.0.

### Changed

- **AbstractFlow 0.10.0** (npm): the Code node editor gains a **Code assistant** — a chat with the gateway's default text model that knows the node (variables, current body, test input, the sandbox's import rule) and answers in Python with **Insert into editor**; a Code node body returning a value JSON cannot carry (a module, a set…) is reported by the sandbox with its place instead of an HTTP 500.
- **AbstractRuntime 0.10.2**: Code nodes in the `sandbox` permission can import Python's standard library (`json`, `re`, `datetime`, `math`, `collections`, `itertools`, `urllib.parse`…); the modules that reach the machine (processes, files, the network, code loading or evaluation), third-party packages and `__import__` stay refused, each refusal naming the reason. `full_access` is unchanged.
- **AbstractRuntime 0.10.1**: the JSON run store answers "which runs are running or waiting" from an in-memory index that re-verifies every candidate against disk, instead of globbing and stat()ing every run file on every poll; the rows are exactly the scan's (differential proof in the runtime's changelog). A store with ten thousand runs answers in milliseconds beside a generating model instead of minutes.
- **abstractgateway 0.15.0**: `GET /runs` shares one computation among identical concurrent asks (1.5 s TTL per plane and query) and answers an archived-only page at once when nothing is archived; the desktop tray gains a Sessions menu with per-session actions, shows the gateway's own memory share next to the machine's, and reports an eject as a measured before → after.
- **Observer 0.8.0**: the board shows one card per task with the chain of subruns inside (each with its own words, stop control and ask), a lane-level cancel-all that cancels task roots, stuck runs named by the step whose subrun ended, the last known board painted at once on reload, and app-level fetch failures reported as one connection notice instead of among a run's steps; the run header counts failed steps of every kind.

## [0.11.0] - 2026-10-15

Workflows without code, and round 16 — pins abstractcore 2.26.0, AbstractRuntime 0.10.0, abstractgateway 0.14.0
(console crate 0.16.0), abstractvoice 0.15.0, abstractassistant 0.13.2; npm flow 0.9.0, code 0.11.2 (crate
abstractcode 0.10.0), observer 0.7.1, entity 0.7.1, ui-kit 0.8.7; continuum 0.7.0, abstractagent 0.3.19,
abstractmusic 0.1.16 unchanged.

### Added
- Flow editor (AbstractFlow 0.9.0, AbstractRuntime 0.10.0): workflows without code. **String Template** is a text
  written on the node with variable chips (type `@` to pick a run variable or one of the node's inputs);
  **Set Variables** has one row per variable (name, type, value), and **Get Variables**, **Add to List Variable**
  and **Loop Limit** are nodes. A **limit on a repeating wire**: the editor finds the execution wires that make a
  path repeat (an If/Else wired back to a ForEach), shows a ↺ badge halfway along each, and a click sets "repeat
  at most N times"; at the limit the flow goes on through the If/Else's other branch, with no exit pin to wire.
  Relay dots route one output to several inputs; dropping a wire on empty canvas opens a small menu; If/Else
  branches can be swapped on the canvas; per-path wires can be drawn.
- Flow editor: the execution view has bigger nodes, straight wires and a card on hover for every node (model,
  inputs, outputs and system prompt for LLM calls and Agents; what Set Variables sets; what a ForEach loops
  over; a wire's limit); a run pulse (time so far, estimate, model calls, tokens) and an optional run spotlight;
  Publish is a labelled green button; a start screen with Create Flow and Open Flow; a New flow dialog with an
  interface picker.
- AbstractCode terminal 0.10.0: a user card, folded reasoning cycle panels, hold Space to talk, a JSON view, a
  theme menu; sessions, the prompt queue and `/goal` live on the gateway (nothing kept in local files).
- Automations: calendar schedules (`schedule@2`: daily at HH:MM, weekly on chosen days, monthly on day N) in the
  owner's time zone (account preference `time_zone`), DST-correct next run; the gateway serves `next_run_at`,
  `schedule_text` and a schedule preview, and every client shows the served words (kit dialog, Code, Observer,
  Assistant, both consoles).
- Named, endpoint-only API keys for the OpenAI-compatible endpoint (`/api/gateway/me/openai-keys`): shown once,
  valid only at `/v1`, revocable one by one, admin view per account; the console offers named keys as the key.
- Speech-to-text on the GPU: a new `mlx-whisper` engine (Apple Silicon, Metal) behind the same voice engine
  interface; large-v3 recommended everywhere (Apple → mlx-whisper, NVIDIA → faster-whisper on CUDA with cuDNN 9);
  a served hint on stored faster-whisper routes; fresh Apple installs default to mlx-whisper/large-v3.
- Entities: the creator configures their entity (mind, voice, instructions, skills, preferences, workspaces,
  archive/unarchive, Active) within what the admin offers; admins always; roles are exactly admin and member.
- Gateway terminal console 0.16.0: the mouse-first redesign (clickable tabs and row actions, form modals,
  confirmations with buttons) on every screen, incl. the new Preferences time zone, OpenAI keys and entity pages.

### Changed
- AbstractRuntime 0.10.0: an execution wire that loops back out of a ForEach / For / While body (from inside the
  body to the loop node itself or to anything before it) is refused when the flow compiles: "… goes back out of
  <loop>'s loop body: the run would never end. A path inside a loop body can only repeat within the body; to
  repeat the whole loop, wire the loop-back after the loop's done." The editor's run checks say the same before
  Run or Publish (backlog 1018).
- Publishing a workflow no longer rebuilds every service: bundle-only changes swap the workflow registry on the
  running runtime (prompt caches survive, `/api/health` keeps answering); runs in flight finish on the version they
  started with; every publish response says what it reloaded.

### Fixed
- AbstractCode terminal: the answer is no longer shown twice when the last reasoning cycle is the answer.
- AbstractAssistant 0.13.2: no empty reply bubble while a sub-agent thinks; the live card appears with the first
  words of the reply, the thinking folded under a small toggle.
- Set Variables writes only what its own pins carry; keys of the previous step's output are no longer written as
  variables.
- Admins can manage entities that live in a member's runtime (no silent 404).

## [0.10.1] - 2026-10-08

A patch release: the gateway no longer hangs on Read aloud, upgrades from 0.9.x keep every allowed
folder, and the Linux sandbox, the browser probe, the terminal clients and the Flow editor catch up
with 0.10.0.

### Fixed

- **A gateway no longer restarts when the computer wakes from sleep** (AbstractGateway 0.13.1). The
  watchdog decides that the gateway hung from whether its event loop makes progress, not from how
  much time passed, so the clock jump of a wake is not mistaken for a hang.
- **The gateway no longer hangs on Read aloud** (AbstractGateway 0.13.1, AbstractRuntime 0.9.1).
  Streamed speech is never a wait of the run: nothing durable exists while audio plays, and the child
  run is recorded completed when the stream ends, so a conversation no longer shows "Waiting for an
  event" during Read aloud. A Read aloud left unfinished by a restart is closed at the next start
  ("Read aloud was interrupted because the gateway restarted …"). Each stream runs off the event loop
  within the voice synthesis limit; past it a request gets "Read aloud is busy", and a busy engine is
  announced with a `queued` line ("Waiting for the voice engine: …"). Buffered request bodies are
  replayed through one helper, which removes a second busy loop in the core endpoint.
- **Upgrading from 0.9.x keeps every allowed folder** (AbstractGateway 0.13.1). The 0.13.0 workspace
  migration hid allowed folders under the folder the gateway was started in (usually your home
  folder): they were missing from Accounts → Workspaces and were not listed as dropped. The
  migration no longer guesses that folder, and a store 0.13.0 already migrated is repaired once at
  the next start (the lost rows come back, a path already listed keeps its mode, each restored row is
  in the audit log).
- **Linux command sandbox: an allowed workspace inside a refused folder is reachable** (AbstractCore
  2.25.1). Under bubblewrap every command in such a workspace failed; the most specific workspace now
  wins on Linux as on macOS.
- **The agent repairs a rejected tool-call format** (AbstractAgent 0.3.19). When the model's tool
  call is refused (invalid syntax or an unavailable tool) and no call was accepted, ReAct asks again
  with the available tools, at most twice per turn.
- **Console pages read cleanly** (AbstractGateway 0.13.1, AbstractCore 2.25.1). Multimodal shows
  each route and capability in its own column, and its Weights cell says whether the model's weights
  are on this computer (a pill, one sentence and a tooltip) for every provider a route can name. No
  settings hide behind "Advanced" any more: the Email settings show **Sign-in app** and **Recipients
  and limits** as sections. Tables keep their columns and come back from cards when the window grows.
- macOS 13: the installer already picks the light profile there (MLX publishes no wheels below
  macOS 14). It now records why, so running it again after a macOS update adds the apple profile
  instead of keeping light. An explicit `--profile light` is still kept. The install guide and the
  FAQ say that `[apple]` needs macOS 14 or newer and that `pip install "abstractframework[apple]"`
  does not resolve on macOS 13.

### Added

- **Default workflow per account** (AbstractGateway 0.13.1, AbstractAssistant 0.13.1, Code Web
  0.11.1). The gateway keeps each account's default workflow per app (`GET`/`PUT
  /api/gateway/accounts/{me|account}/preferences`); the admin's setting stays the gateway default.
  The console's Accounts page has a **Preferences** action on every row, the Assistant's Settings →
  Workflow and Code's Workflow → **Default for new conversations** read and write it (a choice kept
  on the device is uploaded once, then the gateway's value is used everywhere).
- **Last restart after a hang** (AbstractGateway 0.13.1). Before the watchdog restarts a hung gateway
  it writes `<data dir>/incidents/watchdog-<stamp>.json` and a stack dump; the console's Resources
  page and the terminal console's F3 show **Last restart** with the reason and the files.
- **The gateway terminal console matches the web console** (`abstractgateway-console` 0.15.1):
  workspaces on Accounts (`E` Eligible workspaces, `w` on every row) with the web's words,
  **Preferences** (`p`), the memory and compute line in the title bar, **Last restart** in F3; the
  separate Workspaces page is gone (`W` opens Accounts).
- **AbstractCode's terminal client has workspaces and the sandbox line** (`abstractcode` 0.9.1):
  `/workspace` opens this conversation's workspace chooser (and **My default workspaces**),
  `/schedule` has Workspaces and Title and limits steps, tool cards show the command sandbox state and
  every command shows its `Sandbox:` line.
- **Flow uses dedicated icons** (Flow 0.8.1, UI Kit 0.8.6): image, video, camera, music, database,
  branch, loop, variable, minus, divide, function, zoom in, zoom out, fit view and lock, in the
  palette, the canvas cards and the canvas controls.
- **Flow reads at a glance** (Flow 0.8.1): one colour per node category in the palette and on the
  canvas (light and dark), run status icons on the node cards, and a tap on a node opens its
  properties while a drag only moves it.

### Security

- **`browser_probe` keeps local pages inside the run's workspaces** (AbstractCore 2.25.1,
  AbstractRuntime 0.9.1). A local page is served to the headless browser from a private loopback
  address limited to the files the run may read, never as `file://`, so a page in an allowed
  workspace cannot show a refused folder's files (`<img src="file:///…">`, `../` links, symlinks);
  refused loads are listed in the report.
- **macOS command sandbox: the shared temp folders are denied** (AbstractCore 2.25.1). Under "Deny
  everything, allow listed workspaces", `/private/tmp` and `/private/var/folders` are now unreadable
  and unwritable like user data (an unlisted file there was readable before); system folders stay
  readable and unwritable, and the run's private temporary folder keeps working.

### Changed

- The gateway launchers (`scripts/gateway.sh`, `gateway-local.sh`, `gateway-flow-local.sh`, and the
  `af.sh`/`start.sh` stacks that run them) pass the backlog folder and the backlog exec runner as
  `serve --backlog-root <folder> --exec-runner on|off`, and the data dir as `serve --data-dir`,
  instead of exporting `ABSTRACTGATEWAY_TRIAGE_REPO_ROOT` / `ABSTRACTGATEWAY_BACKLOG_EXEC_RUNNER` /
  `ABSTRACTGATEWAY_DATA_DIR`. A gateway older than 0.13.0 still gets the variables, with one printed
  note. `gateway.sh --print` and `gateway-local.sh --print` show the serve command and change nothing.
- Repository links use the canonical GitHub names (`lpalbou/AbstractCore`, `lpalbou/Abstract3D`, …);
  `scripts/clone.sh` clones `lpalbou/Abstract3D`.
- The browser apps' CI fails when `package-lock.json` lags `package.json` or resolves a shared UI
  package below its floor (`npm run check:lock` in Code Web, Flow, Observer, Continuum and Entity).
- Pin AbstractGateway 0.13.1, AbstractCore 2.25.1, AbstractRuntime 0.9.1, AbstractAgent 0.3.19 and
  AbstractAssistant 0.13.1; the installers install Code Web 0.11.1 and Flow 0.8.1 (UI Kit 0.8.6 from
  AbstractUIC 0.6.1), Observer 0.7.0, Continuum 0.7.0 and Entity 0.7.0 (unchanged), the gateway
  terminal console 0.15.1 and AbstractCode 0.9.1. AbstractVoice 0.14.0, AbstractMusic 0.1.16 and the
  other pins are unchanged.

## [0.10.0] - 2026-10-05

### Added

- The gateway serves its OpenAI-compatible API at `http://<host>:<port>/v1` with its own console page,
  **Models → OpenAI API**: status and base URL, your API key (your gateway token, masked with reveal
  and copy), access settings for admins (Protected or Open, and who can connect: this machine, your
  network, your tailnet or anywhere), a per-account **OpenAI API** switch, example requests, and a log
  of recent requests that opens to the recorded request and response. Structured outputs
  (`response_format` `json_object` and `json_schema`) work for every provider the gateway routes to.
- The gateway web and terminal consoles share one layout: Accounts (users and entities in one list,
  archive and unarchive), Workflows, Skills & MCP, Runtimes, Apps, Providers (local engines included),
  OpenAI API, Models (one list with downloads not in the catalog; delete a downloaded model), Multimodal,
  Resources, Sandbox, Network (every detected address, Tailscale included) and About.
- Code Web: Automations and Conversations drawers with compact cards, archive and unarchive for
  conversations and automations (`Archived · N`), and a right-hand rail (Activity, Files, Model,
  Workflow, Workspace, Tools, Skills, Voice) whose settings follow the selected conversation or
  automation. The Code terminal client offers the same panels, cards, archive and voice.
- Voice everywhere through the gateway: the shared Voice settings show the gateway's own default
  engines, let you pick the output device and the microphone, and test both; Code (web and terminal),
  Observer and Entity speak replies and take dictation through the gateway.
- One About card in every app and console (app, AbstractFramework and gateway versions, links), and a
  shared audio player for audio files.
- A hung gateway restarts: when its event loop has not run for `--watchdog-seconds` (default 30, `0`
  turns it off), `abstractgateway serve` exits with code 75 and its supervisor starts it again;
  `/api/health` reports the watchdog.
- Workspaces in two dimensions (AbstractGateway 0.13.0, AbstractRuntime 0.9.0, UI Kit 0.8.1): the
  admin chooses a posture, **Deny everything, allow listed workspaces** (the default) or **Allow
  everything, refuse listed workspaces** (with a Read-only or Read & write default for everything
  else), one **Shared workspace** (always Read & write) and workspaces that are Read-only, Read &
  write or Refused, in one modal at the top of **Accounts**. Each account can only narrow them, from
  its **Workspace** row action or the Workspace settings of AbstractCode, Observer, Flow and the
  Assistant, which share one chooser and one wording with the gateway's one-line summary.
- The agent is told its workspaces: every tool-using call lists its working directory, the shared
  workspace and each allowed workspace with its mode. A file it writes without a full path lands in
  the conversation's private folder, never in the shared workspace.
- Shell commands are held to the run's workspaces by the operating system (AbstractCore 2.25.0,
  AbstractRuntime 0.9.0, AbstractAgent 0.3.18, AbstractGateway 0.13.0): `execute_command`, the
  persistent shell session, local helpers and `execute_python` run inside an OS sandbox built from the
  same workspaces the file tools get (macOS `sandbox-exec`; Linux bubblewrap, or Landlock for **Deny
  everything, allow listed workspaces**), with the gateway's environment stripped of tokens and keys.
  A host with no sandbox refuses commands with one sentence and the run continues;
  `abstractgateway serve --unsandboxed-commands` allows them again (audited). The run ledger records
  the sandbox and the enforced paths of every command; the Assistant and Code tool settings show the
  state (**Sandboxed to this run's workspaces**), and the Observer and Code run views show one
  `Sandbox: …` line per command. The Linux sandbox is verified in CI (bubblewrap on Ubuntu).
- The console's top bar shows memory used, GPU load and the number of loaded models (refreshed every
  5 seconds, a click opens **Resources**); every address, with **Copy**, is on **Network**.
- The tray's Workflows submenu lists running runs first, then runs waiting for a person or an event,
  then the runs finished in the last 24 hours, each opening in Observer.
- Themed tooltips on every icon button of the consoles and apps (UI Kit 0.8.1).
- Sound effects and music take a length in seconds: AbstractCore's `/v1/audio/music` `seconds`, the
  gateway Sandbox's **Length (seconds)** field and the Assistant's media requests ("a 3 s laser
  sound"); a sound effect runs the Stable Audio 3 SFX checkpoint and lasts 5 seconds by default,
  music 30.
- AbstractAssistant 0.13.0: **New automation** opens the same schedule form as AbstractCode and
  Observer; Settings → **Workflow** is its own page (**Gateway default** first, **Open in
  AbstractFlow**); Settings → Tools groups tools in collapsible categories; Settings → Appearance
  shows the Accessibility permission with **Configure**; the Voice page shows the gateway's engines
  read-only with **Change under Models**.

### Changed

- A gateway upgraded from 0.12 converts its workspace settings once at its first start: the old access
  modes, per-user allow and deny lists, launch-folder trust and "Any folder (old clients)" become the
  posture and rows above; the old settings keys and routes are refused afterwards. A fresh gateway's
  shared workspace is `<data dir>/workspace`; an existing install keeps its current one.
- The gateway terminal console's **Workspaces** page says workspaces are managed from Accounts in the
  web console for this release.
- **Apps → Assistant** reports, opens and watches the same Assistant: the installed package, else the
  app bundle. When the other one is running, the card and the tray say so.
- **Apps** shows an available update on every row: the browser apps and the Assistant offer **Update
  to x.y.z** (the Assistant is quit and opened again on the new version when the gateway started it);
  an app started elsewhere or installed from a source checkout shows **Latest x.y.z** with where to
  update it. An update whose version did not land fails and restarts nothing. The web and terminal
  consoles (`u`) show the same labels; new releases appear within 10 minutes without a restart.
- Workspace nesting: the most specific workspace wins. Refusing a folder and allowing a folder inside
  it is valid (the inner folder is reachable, the rest stays refused); a refused folder inside an
  allowed one refuses its subtree; built-in protected folders stay refused whatever is listed inside.
  The gateway, the agent's file tools and the command sandbox apply the same rule.
- `/core/v1` answers with a 308 redirect to `/v1` for this release and is deprecated: point clients at
  `/v1`.
- Pin AbstractGateway 0.13.0, AbstractCore 2.25.0, AbstractRuntime 0.9.0, AbstractAgent 0.3.18
  (`execute_python` inside the command sandbox), AbstractVoice 0.14.0, AbstractMusic 0.1.16 (the
  sound-effect checkpoint and length fix) and AbstractAssistant 0.13.0;
  the installers install Code Web 0.11.0, Observer 0.7.0, Flow 0.8.0, Continuum 0.7.0 and Entity
  0.7.0 (built with UI Kit 0.8.1 and Panel Chat 0.4.0 from AbstractUIC), the gateway terminal
  console 0.15.0 and AbstractCode 0.9.0.

## [0.9.6] - 2026-10-03

- Assistant, Code Web and Observer include workflow and tool selection when creating or editing automations, alongside the growing-context budget and Email result recipients.
- Code Web groups workspace settings into a responsive drawer with six categories. Appearance, About, connection and the docs assistant remain in the top bar. User and trigger cards occupy 75% of the panel, aligned to the right with normal text alignment.
- Conversation and automation answers share narration controls, an animated loading indicator and incremental audio playback. Sidebar refreshes preserve their layout.
- Pin AbstractAssistant 0.12.3, Code Web 0.10.3 and Observer 0.6.2. The browser apps include UI Kit 0.5.2 and Panel Chat 0.2.5 from AbstractUIC 0.5.3. Both installers upgrade installed apps to these versions.

## [0.9.5] - 2026-10-03

### Added

- Gateway Network controls for exposing AbstractCore’s OpenAI-compatible endpoint, including dedicated token management and open local-network access.

### Changed

- Pin AbstractCore 2.24.0, AbstractRuntime 0.8.5 and AbstractGateway 0.12.0; update the installer release matrix so `install.sh` upgrades to these versions.


## [0.9.4] - 2026-10-02

- Automations in Assistant, Code Web and Observer support a configurable growing-context budget at creation and editing, defaulting to 50,000 tokens. The budget control appears only for Growing context.
- Email result delivers each completed result to the selected Recipients. Code shows loading messages and spinners for conversations and automations, including initial gateway discovery.
- Pins AbstractRuntime 0.8.4, AbstractGateway 0.11.3 and AbstractAssistant 0.12.2. Installer app versions are Code 0.10.2 and Observer 0.6.1, both using UI Kit 0.5.1 (AbstractUIC release 0.5.2).

## [0.9.3] - 2026-10-02

### Fixed

- Pins abstractcore 2.23.1: on the in-gateway MLX lane the prefix cache is sized to the machine
  (`min(8 GiB, working set / 4)` with a 512 MiB reserve), so a 24 GB Mac running Qwen3.8-27B keeps
  the conversation warm instead of re-prefilling it every turn; and a text route with no
  `speculation` key inherits optional MTP on a verified MTP model (only "Off" turns it off), which
  restores speculative decoding where a console save had dropped the key.
- Pins abstractgateway 0.11.2: "Default workflow per app" always resolves a default for every app
  interface that has an available workflow (shipped bundle first, else the newest); "Clients choose"
  is gone, and each workflow is listed once across registry scopes.
- Pins abstractassistant 0.12.1: runs any registry scope the gateway resolves (fixes "Not sent —
  Unsupported workflow registry_scope for AbstractAssistant: private"), and Settings no longer offers
  "Keep the session after this app closes" (sessions belong to the gateway).

## [0.9.2] - 2026-10-02

### Changed

- Installs AbstractCode web 0.10.1 (`@abstractframework/code`, `AF_NPM_APPS` in `install.sh` and
  `install.ps1`, `NPM_RELEASE_VERSIONS`, the install manifest): New conversation is a "+" in the
  Conversations header, the run header drops its duplicated workflow text and opens Run settings from
  a gear icon, the live model progress line stays visible at phone width, and a subflow finishing
  reads "subflow finished" in the Activity panel. Python pins unchanged from 0.9.1. README matrix,
  docs and llms regenerated.

## [0.9.1] - 2026-10-02

### Changed

- Pins abstractgateway 0.11.1: the gateway never caps an entity's output (the model works at its
  full capacity; the `ABSTRACTGATEWAY_ENTITY_MAX_OUTPUT_TOKENS` variable is gone and the chat-open
  `max_output_tokens` field is ignored with a deprecation line), and its boot applies the
  installer's `apps-upgrade.pending`, and AbstractCode runs get `send_email` when Agent email tools
  are on (the run input schema serves the effective tools default). Install matrices, the manifest, README and docs regenerated;
  the docs' app and core console version tables now name the 0.9.0 releases (flow 0.7.0, code
  0.10.0, observer 0.6.0, entity 0.6.0, abstractcore 2.23.0, abstractcore-console 0.7.0).

### Fixed

- The installer upgrades the browser apps: on every install and upgrade (`install.sh`, `install.ps1`,
  and the console's **Update**, which runs `--no-start`), each app the gateway has installed is
  brought to the release's pinned version through `abstractgateway apps update <app> --version
  <version>` (a running app restarts on the new bundle); `--print` lists the planned updates, the
  summary lists each app's version, and a failed update is reported in red with exit status 1. With
  no gateway running, the versions go to `<data dir>/apps-upgrade.pending` for the gateway's next
  start. Before, an upgrade left the apps on their old versions (Code web 0.9.0 after 0.9.0).

## [0.9.0] - 2026-10-01

### Changed

- Pins abstractgateway 0.11.0 (accounts: users + entities in one table, archive instead of delete, entity mailboxes, self token rotation; recipient rules with Allowed/Denied lists; workflows ownership, availability and Open; Skills & MCP with tools of enabled servers offered to agent runs; Providers and Engines merged; the Sandbox on the kit chat; apps behind an https proxy; a health check that never blocks the event loop; the entity door without environment variables), abstractcore 2.23.0 (recipient rules, mailbox discovery, MCP client handshake, console Email tab), AbstractRuntime 0.8.3 (MCP facade), abstractassistant 0.12.0 (executable workflows only); npm apps flow 0.7.0, code 0.10.0, observer 0.6.0, entity 0.6.0 (responsive polish, shared WorkflowPicker, Code sidebar panels, Observer run view, Entity settings on the kit pickers); crate abstractgateway-console 0.14.0; install matrices and the manifest regenerated.

## [0.8.0] - 2026-10-01

The consoles' email and accounts screens are redesigned, the installer never installs less because
of the network, and the console and the apps work over https through `tailscale serve`. Pins:
AbstractGateway 0.10.0, AbstractCore 2.22.0, AbstractRuntime 0.8.2 and AbstractAssistant 0.11.0;
the terminal consoles `abstractgateway-console` 0.13.0 and `abstractcore-console` 0.6.0 and
AbstractCode's terminal client `abstractcode` 0.8.0; the
browser apps Code 0.9.0, Flow 0.6.0, Observer 0.5.0, Continuum 0.6.0 and Entity 0.5.0. Every other
version is unchanged from 0.7.2.

### Changed

- **Email address and mailbox, named apart.** Your **email address** is where sign-in codes and
  notifications go; your **mailbox** is the connection your agents and automations read and send
  with. The mailbox tabs are **IMAP** (first and selected), **Google** and **Microsoft**. The IMAP
  form shows every server field, pre-filled from the address with the standard settings and then
  the discovered ones (never over a field you edited), asks for no user name, and offers a Login
  field only through **My provider uses a different login name**. Connecting fills your email
  address when it is empty. A connected mailbox has an **Active** switch; **Advanced** holds three
  sentences: who your agents may send to, "At most 100 per hour and 1000 per day.", and the watch
  folder. Same layout in the gateway's web and terminal consoles and AbstractCore's.
- **Send limits default to 100 per hour and 1000 per day** (were 20 and 100). Limits you set
  yourself are kept on upgrade; an account that kept the old defaults follows the new ones.
- **Notifications are two switches, Job failed and Approval needed**, both on once a mailbox is
  connected. **Send a test** answers with a sentence: "Sent to …" or why not ("Not sent: hourly
  limit reached (100 of 100 this hour) — resets at 14:05."), with reset times in your local time.
- **One Accounts page.** The gateway web console's **Accounts** page is one table of users and
  entities (Name with an Admin / User / Entity chip, Email address, Mailbox, Runtime, an **Active** switch; actions Email, Logs,
  Workspace, Rotate, Manage, Delete, each with its reason when it cannot apply), with **Create
  user** and **Create entity**. **Email for everyone** below it holds the administrator's
  **Mailboxes for users** switch, with **Agent email tools for users** and **Sign-in by email**
  under Advanced. **Logs** shows an account's activity from the gateway's audit log. An
  administrator sees every account; a user sees only themself and the entities they created, in
  the consoles and the API.
- **Sidebar groups and Setup.** The web console groups its pages as Accounts; Work
  (Workflows, Runtimes, Apps); Models (Providers, Models, Engines, Multimodal); System (Resources,
  Sandbox, Network). **Setup** at the bottom of the sidebar runs the first-run guide again and keeps
  your choices unless you replace them. The terminal console uses the same groups and `S` for
  Setup.
- **Sign-in by email says what happened.** **Forgot your token? Email me a sign-in code** answers
  with the outcome: the code is on its way to a masked address, the account has no email address or
  no mailbox to send from, or the send failed.
- Every on/off setting in the consoles and the apps is a switch named by what it controls.

### Added

- **https through Tailscale.** `tailscale serve --bg http://127.0.0.1:<port>` on the gateway's
  computer serves the console and every app at `https://<host>.<tailnet>.ts.net/`, with sign-in,
  `Secure` cookies and app handover, and the Network setting can stay `localhost`. Voice and camera
  in the browser need this https address. See
  [Phones and tablets: Reached through Tailscale](docs/guide/deployment-iphone.md#reached-through-tailscale-https).
- **The apps work over plain http from another machine.** Opened at `http://<address>:8080/apps/<app>/`
  (a LAN or Tailscale address), the apps start and copy buttons work; a feature that needs https
  says so.
- AbstractCode's web sidebar shows 25 conversations with **Load more**; the Observer opens a run
  from a `#run/<run_id>` link (the Accounts page's Logs link to it).

### Fixed

- **Transcription no longer shows "Engine missing: unknown AbstractVoice engine 'huggingface'".**
  The recommended setup stores the transcription engine's route; a route written that way before
  is repaired when the configuration loads (a backup is written first).
- **Sign-in through a proxy on the gateway's computer** (such as `tailscale serve`) no longer answers
  403 "origin not allowed"; app manifests and icons load without an app session.
- **Pausing an automation also stops its retries**: an occurrence waiting in retry backoff is
  cancelled.
- **Resuming an email automation wakes the mail watcher at once**, so mail that arrives right after
  the resume triggers it.
- **Two Node.js installs at once** (two apps, or an app and **Install Node.js**) no longer fail one
  of them; Node.js is downloaded once.
- **Stopping the gateway while it starts** waits for the startup and stops what it started.
- **AbstractCore keeps settings it does not know.** A settings save keeps keys you added to
  `abstractcore.json` and keys written by a newer version.
- **Server file routes never serve the gateway's data folder or credential folders**, so received
  mail and run ledgers of other users cannot be read through `/files/read`. Administrators never
  read mail.

- **An upgrade never installs less because of the network.** A server error while downloading (a
  502 on PyTorch's wheel) made the installer drop local voice and finish green without it. Now any
  network failure of a uv install (HTTP 5xx, 429, 408, a DNS, connect, reset or closed connection, a
  timeout, a download cut off, uv's `Request failed after N retries`) runs the same full install
  again on the index-lag waits (15, 30, 60, then 120 s; 8 attempts over about 10 minutes), then stops
  with exit code 1, uv's cause in red and the exact command to run again. uv changes the gateway's
  environment only after every download succeeded, so the previous gateway stays installed and
  working. Python's download and nodejs-wheel get
  the same retries. `install.sh` and `install.ps1`.
- **Local voice left out is said in red.** The voice fallback now runs only for a deterministic
  incompatibility (uv's resolution failure, e.g. `has no wheels with a matching platform tag`, a failed
  build, a broken file). The warning gives uv's reason, the summary's first line says `… but NOT
  everything was installed:`, the `Voice:` line is red, the output ends with `NOT installed:` and
  `bootstrap.env` records `VOICE_SKIPPED=<reason>`.
- **The terminal console and abstractcode wait for crates.io.** Right after a crate publish, `cargo
  install --version <pin>` answered `could not find ... in registry` and the console was skipped with a
  warning. crates.io's index lag and cargo's network failures now get the same waits; when they run
  out the rest of the install goes on, the summary says in red which crate was not built, and the
  installer exits with code 1.
- **A port changed in a console survives an upgrade.** A re-run without `--port` (the consoles'
  **Update**) read the port from `bootstrap.env`, wrote it over the gateway's Network setting and
  restarted the gateway on the old port. The installer now reads `abstractgateway network status
  --json` first: a stored port wins, is recorded in `bootstrap.env`, and is never overwritten unless
  `--port` is given; a stored port held by another program stops the install with what to do
  instead of moving to another port.
- **Upgrading an install older than 0.6.1 no longer turns options off.** An option the installer did
  not have when that install was made (the terminal console before gateway 0.6.0, abstractcode and the
  AbstractCore commands before gateway 0.7.1) was read as opted out, so a 0.4.0 install kept
  `--no-core-cli` on its first upgrade. Such an option now takes today's default, dated by the
  recorded `GATEWAY_VERSION`, and the installer says so.

### Documentation

- The root docs describe the email address and mailbox screens, the Accounts page, the sidebar
  groups and Setup, sign-in by email, the installer's retry, and https through Tailscale
  ([Email integration](docs/guide/email-integration.md),
  [Phones and tablets](docs/guide/deployment-iphone.md), [Install](docs/install.md),
  [Glossary](docs/glossary.md)).
- Per-user email in
  [Email integration](docs/guide/email-integration.md) and the
  [Email inbox agent](docs/scenarios/email-inbox-agent.md) scenario (settings in the consoles;
  agent email tools off by default; recipient allowlist starting with your own address; the
  framework's own automatic mail never triggers an automation; sign-in by email), phones and
  tablets through the gateway's one address in [Phones and tablets](docs/guide/deployment-iphone.md)
  and the [Phone thin client](docs/scenarios/phone-thin-client.md) scenario, responsive apps in the
  README, index, architecture, FAQ and getting started, email terms in the glossary, and email rows
  in Troubleshooting and Automations.

## [0.7.2] - 2026-09-30

Every screen works on phones, tablets and any window size. Pins: AbstractGateway 0.9.0 and
AbstractCore 2.21.0 (responsive web consoles); the browser apps Flow 0.5.0, Code 0.8.0, Observer
0.4.0, Continuum 0.5.0 and Entity 0.4.0 (responsive layouts, on `@abstractframework/ui-kit` 0.3.2
and `panel-chat` 0.2.1). Every other version is unchanged from 0.7.1.

### Changed

- **Responsive everywhere.** The gateway and AbstractCore web consoles and the five browser apps
  follow one responsive system: the framework breakpoints (480, 768, 1024 and 1440 px wide, plus
  500 px tall for phone landscape), sidebars that become drawers below 1024 px, dialogs that open
  as bottom sheets on small screens, 44 px touch targets and 16 px form fields on touch screens, and
  pages that respect the notch and home-indicator areas. See each app's changelog for details.

### Fixed

- **A new email automation reacts to the mail you send to test it.** Creating a "When an email
  arrives" automation wakes the mail watcher, which marks where new mail starts within seconds, so
  a message sent right after creation is processed.
- **A new or resumed email automation no longer runs on old mail.** After a time with no email
  automation active, the next one received everything that had arrived meanwhile as new mail. That
  mail is now treated as already there (mail that arrives while the gateway itself is down is
  still read when it is back).
- **An upgrade right after a release no longer installs less.** When one of PyPI's mirrors had not
  yet listed a version the release pins, uv answered `there is no version of
  abstractgateway[gpu]==0.8.1`, and the installer took that for a system without the voice wheels
  and installed without local voice. install.sh and install.ps1 (and so the consoles' **Update** action, which runs install.sh) now recognise that
  case from uv's exit code 1, its resolution failure, and its exact-pin wording for a package the
  installer itself pinned (or from a download of that pinned version's own file that answers 404:
  the list shows it, the file is not served yet), and run the same install again, with every feature, after 15 s, 30 s,
  60 s and 120 s waits (8 attempts, about 10 minutes), printing `PyPI hasn't published
  abstractgateway 0.8.1 to every mirror yet; retrying in 30 s (attempt 3/8)`. After that they stop
  with the cause and what to do, never with a smaller install. The fallbacks for systems without
  the voice or llama.cpp wheels are unchanged. The voice requirement now carries the release's
  AbstractVoice version (`abstractvoice[supertonic,stt]==0.13.2`), which the release matrix already
  enforced, so uv names a missing AbstractVoice in the same exact-pin form. See
  [Right after a release](docs/install.md#right-after-a-release).

## [0.7.1] - 2026-09-30

A patch release. Pins: AbstractCore 2.20.2, AbstractRuntime 0.8.1 and AbstractGateway 0.8.1; every
other version (the terminal consoles, the browser apps, AbstractAssistant 0.10.0) is unchanged
from 0.7.0.

### Fixed

- **Email automations never trigger themselves.** An automation set to "Email me the result" whose
  filter matched its own result email ran again on every result. Every message the framework sends
  automatically (notifications, sign-in codes, anything an automation sends) now carries
  `Auto-Submitted: auto-generated` (RFC 3834) and an `X-AbstractFramework-Automation` header, its
  Message-ID is recorded, and the mail watcher never runs an automation on your own automatic
  mail. **When an email arrives** also ignores automatic mail from others (auto-replies, vacation
  notices) by default; its `auto_submitted: "admit"` option turns that off. See the gateway's
  email guide.
- **Voice on a light install.** Text-to-speech returned an error on a fresh light install of a
  large Mac: the recommended text model there was an MLX build, which the light profile does not
  install, and speech went through the text model. Speech, transcription and image generation no
  longer need a text model, and recommendations only name engines your install has: without MLX
  the Mac's memory tier runs on LM Studio (`qwen/qwen3.5-9b` below 24 GB, `qwen/qwen3.8-27b` from
  24 GB). A light install seeded by 0.7.0 keeps its stored route and sees it flagged; set the text
  route in the console (Models, or Settings) to change it.
- The gateway no longer marks a media request's child run failed ("workflow ... not registered
  (after 40 consecutive attempts)").
- A chat's email to your own address runs without asking, and "your own address" is the one **My
  email** shows (your user email, else the connected mailbox's address).
- A run started through the API without a tool list gets the email tools when you turned on agent
  email tools.
- Moving a model route to another provider drops the old engine's speculation setting (an LM Studio
  route no longer keeps an MLX route's `native_mtp`).
- A live reply no longer misses its end when the run finished just as the gateway was reading its
  stream.
- `install.sh` on Linux with an NVIDIA GPU: **The same steps by hand** now include llama.cpp's CUDA
  build (the listed install line takes its CPU build).

### Changed

- The installers do not build the AbstractCore terminal console (`abstractcore-console`); it is
  listed with each release and installed with `cargo install abstractcore-console` for a
  standalone `abstractcore serve` (the gateway's terminal console has its Models and Engines
  screens). See [Install](docs/install.md#apps-and-tools-outside-pip).

## [0.7.0] - 2026-09-30

Email for each user, and installer fixes. Pins: AbstractCore 2.20.1, AbstractRuntime 0.8.0,
AbstractGateway 0.8.0 and AbstractAssistant 0.10.0; the terminal consoles are
`abstractgateway-console` 0.12.0 and `abstractcore-console` 0.5.0, and the browser apps
AbstractCode web 0.7.0 and AbstractObserver 0.3.0 (built on AbstractUIC ui-kit 0.2.0 and panel-chat
0.1.21). Every other version is unchanged from 0.6.3.

### Added

- **Your own mailbox on the gateway.** Each user connects their own email account (IMAP/SMTP with a
  password or app password, or OAuth2 for Google and Microsoft) in the web console (**Users → My
  email**), the terminal console (`@` on the Users screen) or `PUT /api/gateway/me/email`. The
  account is tested before it is saved, stored in the user's own data folder with its credentials
  encrypted, and every connection verifies TLS. The mailbox is read-only. Each user sets a recipient
  policy (allowlist or denylist of addresses and domains) and send limits (20 per hour and 100 per
  day by default); every send passes them. AbstractCore on its own gets the same account, one per
  install: `abstractcore email ...`, the core web console's **Email** tab and the core terminal
  console's Email screen. See [Configuration](docs/configuration.md#email-accounts).
  `abstractcore email connect --password-stdin` (and `--client-secret-stdin` for OAuth) reads the
  secret from stdin, so it never appears on a command line (AbstractCore 2.20.1).
- **Email automations.** The Assistant, the Observer and AbstractCode's browser client offer **When
  an email arrives** (the `email.received@1` trigger: typed filters on sender, recipient, subject and
  attachments; hourly batches by default for automations that run a model, never more often than
  every 60 seconds; each message read once), **Email me the result**, and the recipients an
  automation may email without asking (only you, by default). Inbound mail reaches the agent as
  untrusted data in a fixed frame; an email-triggered automation never follows links from an email
  (`fetch_url` and `browser_probe` ask) unless you name those tools. See
  [Email automations](docs/automations.md#email-automations).
- **Email notifications**, off until you turn them on in **My email → Notifications**: automation
  results and failures (for automations set to email you), a run waiting for your approval, and
  runs started with an email notice. Each notice is sent once from a durable outbox, through your
  own account, to your registered address.
- **Sign-in by email**: "Forgot your token?" and "Email me a sign-in code" on the gateway's sign-in
  page for users with a connected account (single-use codes, 10-minute expiry).
- **What administrators decide**: whether email, agent email tools and sign-in by email are
  available, gateway-wide and per user. Agent email tools are off by default: an agent gets the
  email tools only when an administrator made them available, the user's account is connected, and
  the user turned them on. Administrators see a user's mailbox state, never mail.

### Removed

- The `ABSTRACT_EMAIL_*` environment variables, the email accounts file and the gateway's email
  bridge. A gateway or an AbstractCore install that still has them imports that account once into
  the new settings; afterwards each variable still set is named at startup with the setting that
  replaced it.

### Fixed

- **One gateway per data directory when you re-run the installer.** A gateway of this install that
  you started yourself (for example with the summary's Start line) is recognized: it listens on the
  install's port and serves the same data directory, as its serve record
  (`<data dir>/run/gateway-serve.json`) or its `--data-dir` says. `install.sh` and `install.ps1` now
  keep that port and replace the gateway with their own start, instead of moving to the next port
  and starting a second gateway on the same data. A gateway of this install started by hand on
  another port is stopped too. The replacement starts the way the installer starts every gateway, so
  it binds as the gateway's Network setting says (for example 127.0.0.1), not with the `--host` the
  hand-started one was given. With `--no-start` (`-NoStart`, the console's Update) it keeps
  running and the summary says a restart is due. A program that is not this install's gateway
  keeps the port, as before.
- **The installers signal only this install's gateway.** Before any stop, the process must belong
  to your user, run `abstractgateway serve` and serve this data directory; the identity is checked
  again right before the signal (and before a SIGKILL). A `gateway.pid` or serve record left behind
  that names another program (a reused pid) is left alone and said so.
- **Known limit on Windows with start at login on:** Windows does not tell the installer which
  process the login item started, so a gateway of this data directory that you started yourself on
  the install's port is taken for the login item and left running. Stop it and re-run the
  installer to get the login item's gateway.
- **A release published minutes earlier installs at once.** The installers pass
  `--refresh-package` for `abstractgateway` and every package of the release matrix to
  `uv tool install`, so uv asks PyPI again instead of using its cached index page (which could say
  "no version of abstractgateway[gpu]==<pin>" until `uv cache clean abstractgateway`).

### Changed

- **Launch flags in the commands the installers print.** The summary's Start line and the
  background start's command (the "same steps by hand" list) read
  `abstractgateway serve --data-dir <data dir>` (plus `--host`/`--port` when the gateway has no
  Network setting) instead of `ABSTRACTGATEWAY_DATA_DIR=... ABSTRACTGATEWAY_USER_AUTH=1 ...`; the
  gateway starts with user auth on by itself. The installers themselves still pass the data dir to
  the gateway commands they run (`network`, `service install`, `claim-url`) through
  `ABSTRACTGATEWAY_DATA_DIR`. Gateways before 0.3 (`--pin`) keep the environment form.

## [0.6.3] - 2026-09-29

The `gpu` setting on NVIDIA machines, speech-to-text in the fresh setup, and loaded image models
that are reused. Pins: AbstractGateway 0.7.4, AbstractCore 2.19.2, AbstractRuntime 0.7.3,
AbstractVoice 0.13.2, AbstractVision 0.3.33 and Abstract3D 0.3.2; the gateway's terminal console is
`abstractgateway-console` 0.11.2, and the browser client AbstractCode web is 0.6.2. Every other
version, and the other terminal clients, are unchanged from 0.6.2.

### Added

- **The `gpu` setting on Linux + NVIDIA, rehearsed on real hardware with this release.** On
  Ubuntu 26.04 with a Quadro RTX 5000 (16 GB, driver 595.91.07, CUDA 13.2; 4 vCPU, 26 GB RAM),
  `install.sh` installed this release's candidate versions from PyPI in 3 min 1 s (AbstractGateway
  0.7.3, AbstractCore 2.19.1, AbstractRuntime 0.7.2, AbstractVoice 0.13.1 and AbstractVision 0.3.32;
  the patch releases listed under Fixed came after this run). The previous
  install had been removed with `uninstall.sh --yes --purge` and uv's download cache cleared; model
  weights, LM Studio and a Rust toolchain were already on the machine. The Python packages took 39 s
  (about 5.8 GB of wheels), llama.cpp's `cu130` build 18 s (726 MB), compiling the two terminal
  clients with cargo 110 s, and the start and health check 5 s. The install added 14.2 GB on disk.
  Its checks reported PyTorch 2.11.0 on CUDA 13.0, llama.cpp 0.3.35 (`cu130`) with GPU offload and
  Whisper on the GPU. Run again, it reported "already up to date" in 10 s. With **Use recommended
  defaults** and the model weights already downloaded:
  - text with LM Studio (`qwen/qwen3.5-9b`, Q4_K_M, 6.5 GB on the GPU): the first gateway request
    took 23 s including loading the model, the next 12 s for a 318-token answer (308 of them
    reasoning); from AbstractCore in Python about 41 tokens/s;
  - text-to-speech with Supertonic, on the processor: 1.1 to 1.4 s per sentence (3.2 s for the
    first gateway request);
  - image generation with FLUX.2 [klein] 4B through Diffusers, with model CPU offload (7.8 GB
    peak): 41 s to load the model, then 15 to 16 s per 1024x1024 image. Each gateway image request
    loads the model again, so one request takes 54 to 59 s;
  - speech-to-text did not work as installed; see Known issues below.

  vLLM 0.22.1 installs with the gpu setting but was not validated: it needs a C compiler
  (`build-essential`) the first time it starts a model, and on GPUs older than compute capability
  8.0 the `--attention-backend TRITON_ATTN` option. See
  [GPU on Linux (NVIDIA)](docs/install.md#gpu-on-linux-nvidia).
- **`install.sh` on Linux + NVIDIA** installs llama.cpp's CUDA build that matches PyTorch's CUDA
  (PyPI's PyTorch for Linux is a CUDA 13 build, which needs NVIDIA driver 580 or newer; with an
  older driver PyTorch and llama.cpp run on the processor) and keeps it only when it
  loads and offloads to the GPU; otherwise the CPU build goes back and the summary says why. At the
  end it checks that PyTorch sees the GPU and which device Whisper uses (`PyTorch:`, `GGUF:` and
  `Voice:` summary lines), and warns when no C compiler is found for vLLM.
- **`install.ps1` on Windows + NVIDIA** picks the GPU stack from `nvidia-smi` (CUDA 13 with driver
  580 or newer and compute capability 7.5 or newer, CUDA 12 with driver 525 or newer, otherwise the
  CPU), installs PyTorch's CUDA build and llama.cpp's matching prebuilt build (CUDA, then Vulkan,
  then CPU), and ends with GPU checks that replace any part that does not work with one that does.
  The Windows gpu setting is implemented and tested with simulated drivers and wheel-only
  resolves, but it has **not yet been validated on real NVIDIA hardware**. See
  [GPU on Windows (NVIDIA)](docs/install.md#gpu-on-windows-nvidia).
- **Live installer progress.** Both installers show uv's output as it comes, with a
  `still working (… elapsed; last: …)` line after 15 seconds of silence, so a multi-GB download no
  longer looks frozen. `install.ps1` announces the big downloads before they start.

### Changed

- **Only the three install settings in hints.** Every install hint across the framework names
  light (`pip install -U abstractcore`), `abstractcore[apple]` or `abstractcore[gpu]`, or says that
  a capability is not available on this machine, never a bare package or a plugin's own extra
  (AbstractCore 2.19.1, AbstractGateway 0.7.3, AbstractVoice 0.13.1, AbstractRuntime 0.7.2,
  Abstract3D 0.3.2).
- **Smaller gpu setting.** The gpu setting no longer installs MLX-Gen (AbstractVision 0.3.32):
  about 2.1 GB less on Linux, and it installs on Linux distributions with an older glibc.
- **`abstractcore[gpu]` installs on Windows with wheels only** (vLLM is Linux only;
  stable-diffusion.cpp and llama.cpp are left to the installer's prebuilt builds on Windows).
- **Recommendations on NVIDIA machines.** **Use recommended defaults** picks FLUX.2 [klein] 4B
  through Diffusers for image generation on an NVIDIA GPU (it fits a 16 GB card), and the LM Studio
  text download is `qwen/qwen3.5-9b@q4_k_m`, which LM Studio offers on Linux and Windows.
- **AbstractRuntime depends on AbstractCore's three settings** (`abstractcore`, `[apple]`, `[gpu]`),
  and `openai` 2.x is allowed across the stack, so the gpu setting resolves a current vLLM.

### Fixed

- **The approval gate shows in every client.** When the agent's tool call waits for approval, a
  browser or phone that opens the same conversation later now shows the same Allow / Deny card and
  "Approval needed" as the client that started the turn, instead of "Running a tool" and a Steer box
  (AbstractCode web 0.6.2 with `@abstractframework/panel-chat` 0.1.20; two-browser end-to-end test).
- **Speech-to-text without an OpenAI key.** Transcription runs on the configured `input.voice`
  route (for example local Whisper) and no longer needs TTS credentials (AbstractCore 2.19.1,
  AbstractVoice 0.13.1).
- **Speech-to-text in the fresh setup.** The fresh-install defaults and **Use recommended defaults**
  set speech input (`input.voice`: faster-whisper, model `base`) with text, voice and images, so a
  new install transcribes locally without an OpenAI key (AbstractCore 2.19.2, AbstractGateway
  0.7.4). An install that earlier release defaults seeded gains the route once, when it is empty; a
  route you set yourself is kept. PyAV is held below 19, which faster-whisper 1.2.1 needs to read
  audio files (AbstractVoice 0.13.2).
- **Use recommended defaults saves every route it reports**, including on a fresh install right
  after the console read the routes (AbstractCore 2.19.2).
- **Whisper on NVIDIA GPUs.** faster-whisper uses CUDA only when CUDA 12 cuBLAS loads (installed
  with the gpu setting on Linux and Windows), and otherwise runs on the CPU with a warning.
- **llama.cpp on CUDA** loads without importing PyTorch first on Linux, and a GGUF model too large
  for the GPU at its full context tries smaller contexts on the GPU before falling back to the CPU.
- **Image generation on smaller GPUs.** A Diffusers pipeline that does not fit the GPU's free
  memory loads with model CPU offload instead of failing with CUDA out of memory. When even the
  largest component does not fit (for example next to a loaded text model), it falls back to
  sequential CPU offload, which uses much less GPU memory and is slower per step (AbstractVision
  0.3.33). On the Quadro RTX 5000, FLUX.2 [klein] 4B at 768x768 and 4 steps peaked near 1.4 GB and
  took 10.9 to 15.6 s, against 13.4 to 18.5 s with model CPU offload; at about 2.3 s per step
  against 1.5 s, models that run many steps are slower with it.
- **A loaded image model is reused.** After **Load** in the console (or `POST /models/load`), image
  and video requests for that model run on the loaded pipeline instead of loading the model again
  for each request (AbstractRuntime 0.7.3, AbstractGateway 0.7.4). On the rehearsal machine,
  FLUX.2 [klein] 4B images through the gateway took 17 to 19 s each instead of 54 to 59 s. A model
  that was not loaded still runs each request in its own process.
- **Unloading an image model frees its memory.** On CUDA, FLUX.2 [klein] 4B with model CPU offload
  left 16.3 GB held after an unload; it now leaves 0.86 GB (AbstractVision 0.3.33).

### Security

- **Email connections verify TLS.** AbstractCore's mail tools (`list_emails`, `read_email`,
  `send_email`) and the gateway's email bridge check the server certificate and host name, and refuse
  before login when the check fails; a server signed by a private CA is trusted with the new
  `ca_file` field of an account (AbstractCore 2.19.2, AbstractGateway 0.7.4).
- **Automations no longer email anyone the model chooses.** With the default automatic tool
  approval, message-sending tools are no longer pre-approved: a `send_email` to your registered
  email runs unattended, any other recipient waits for your approval (AbstractRuntime 0.7.3,
  AbstractGateway 0.7.4).
- A `password_env_var` / `imap_password_env_var` that is not an environment variable name is refused
  instead of being read as the password (AbstractCore 2.19.2, AbstractGateway 0.7.4).

### Found in the rehearsal

Found in the rehearsal on the Quadro RTX 5000 described above, which ran the candidate versions. The
Fixed entries above address each one.

- **Speech-to-text failed on a fresh gpu install**, for two reasons:
  - **Use recommended defaults** did not set the speech input route (`input.voice`). With no route,
    transcription used OpenAI and failed with "OpenAI audio requires OPENAI_API_KEY".
  - PyAV 19.0.0, released on 2026-09-29, removed an option that faster-whisper 1.2.1 uses to read
    audio files. Every transcription through the gateway then failed with `open() got an unexpected
    keyword argument 'metadata_errors'`.

  With the route set to faster-whisper `base` by hand and PyAV 18, faster-whisper transcribed on the
  GPU with no OpenAI key: 1.0 to 2.3 s per gateway request, and 0.3 GB of GPU memory.
- **An image next to a loaded text model ran out of GPU memory on a 16 GB card.** LM Studio's
  `qwen/qwen3.5-9b` keeps 6.5 GB on the GPU while it is loaded. FLUX.2 [klein] needed 7.8 GB even
  with model CPU offload, so the image request failed with CUDA out of memory after three attempts
  (about 2.5 minutes). With the text model unloaded (`lms unload --all`, or the console's model
  list), the same request worked. In this case AbstractVision 0.3.33 falls back to sequential CPU
  offload (see Fixed above).
- **Use recommended defaults could skip the image route on a fresh install.** On an NVIDIA machine,
  if the button was used within a few seconds of the console reading the routes, it could report the
  image route as already set without saving it. Using it again saved it.

## [0.6.2] - 2026-09-29

One line installs, upgrades and repairs AbstractFramework, and **Update** in the consoles and the
menu-bar icon runs that same line. Pins: AbstractGateway 0.7.2, AbstractCore 2.19.0,
AbstractVision 0.3.31, Abstract3D 0.3.1 (new in the matrix: AbstractCore now installs it) and the
terminal consoles `abstractgateway-console` 0.11.1 and
`abstractcore-console` 0.4.1; every other version is unchanged from 0.6.1.

### Changed

- **One line installs, upgrades and repairs.** Re-running the install line (or double-clicking
  **Install AbstractFramework.command** again) finds the existing install and says what it does:
  `AbstractFramework <yours> found: upgrading to AbstractFramework <latest>` or `already up to
  date` for installs from 0.6.2 on, which record their release. An install made by 0.6.1 or
  earlier recorded none, so its first upgrade says `AbstractFramework found (abstractgateway 0.7.1;
  its release was not recorded): upgrading to AbstractFramework 0.6.2`.
  The summary lists what changed, old -> new, under **Changes**, and ends with `Upgraded: …` or
  `Already up to date: …; nothing changed.` `install.ps1` does the same on Windows. See
  [Upgrade](docs/install.md#upgrade).
- **Update in the web console, the terminal console and the menu-bar icon runs the installer**
  (AbstractGateway 0.7.2). For an install made by the AbstractFramework installer, the check
  compares your AbstractFramework release with the latest one, and **Update** runs the latest
  `install.sh` with `--no-start`. Before you confirm, it shows the installer's address, commit,
  sha256 and the exact command. The result says what moved and offers the restart, says
  **already up to date**, or shows why it didn't finish. On Windows, the check shows the PowerShell
  line to paste. See [From the console or the menu-bar icon](docs/install.md#from-the-console-or-the-menu-bar-icon).
- **Your install options are remembered.** A re-run keeps the profile, port, start at login, a
  custom `--data-dir`, and `--no-console`, `--no-code-cli`, `--no-core-cli`, `--no-tray` and
  `--full`, and says which ones it kept. `--with-console`, `--with-code-cli`, `--with-core-cli`,
  `--with-tray` and `--no-full` (Windows: `-WithConsole`, `-WithCodeCli`, `-WithCoreCli`,
  `-WithTray`, `-NoFull`) turn one back.
- **The libraries land on the release's tested versions.** The installer installs AbstractCore,
  AbstractRuntime, AbstractAgent, AbstractSkill, AbstractMemory, AbstractSemantics and the voice,
  vision, music and 3D packages at exactly the versions of the AbstractFramework release, not only at
  the gateway's minimums. `--print-versions` (`-PrintVersions`) lists the release and that matrix.
  `--pin latest` still installs the newest gateway and libraries, and records no release.
- **The gateway restarts whenever anything changed**, a library alone included: the macOS login
  item through launchd, a running Linux `systemd --user` service with `systemctl --user restart`,
  and a background gateway by starting it again. On Windows the installer stops the gateway before
  it changes any file and starts it again afterwards. AbstractGateway 0.7.2 fixes the macOS
  `5: Input/output error` when the login item is replaced: it waits until launchd has removed the
  previous job and retries. When the login item cannot be registered, the gateway starts in the
  background instead, so an upgrade never leaves it stopped.
- **Upgrading from 0.6.1 or earlier.** Those installs did not record their options, so the first
  re-run reads them from what is installed (the terminal console, `abstractcode`, the tray extra,
  the AbstractCore commands, a `--full` build, a custom data directory through the gateway
  pointer), says what it found and records it; you can also repeat your options once. The Update
  button of AbstractGateway 0.7.1 and earlier cannot upgrade an installer install: re-run the line
  once. See [Upgrading from 0.6.1 or earlier](docs/install.md#upgrading-from-061-or-earlier).
- **`--no-start` (`-NoStart`)** upgrades without starting or restarting the gateway and says when a
  restart is due. It keeps this install's port even when a program the installer did not start
  holds it.
- **One installer at a time.** A second installer for the same data directory (the line re-run
  while a console's Update runs, or the other way round) stops with `another AbstractFramework
  installer is already running` and changes nothing. The lock of an interrupted run is taken over
  by the next one.
- **Install AbstractFramework.command runs the latest installer** from GitHub, so double-clicking
  it again upgrades. It uses the copy it came with only when GitHub cannot be reached, and says so.
- **`--pin latest` (`-Pin latest`) upgrades an existing install** with the same profile, voice and
  llama.cpp setup (`uv tool install --upgrade`), and the summary's upgrade lines give the commands
  that work.
- **AbstractCore has three install settings** (AbstractCore 2.19.0): `pip install abstractcore`
  (light: every remote provider, the built-in tools, media inputs, the server and console, and the
  voice, vision, music and 3D plugins with their remote backends; about 600 MB for AbstractCore
  alone in a fresh Python 3.12 environment), `pip install
  "abstractcore[apple]"` (adds every local engine an Apple silicon Mac runs) and `pip install
  "abstractcore[gpu]"` (adds every local engine an NVIDIA or AMD machine runs). The earlier extra
  names still install as deprecated aliases; see AbstractCore's
  [Installation](https://github.com/lpalbou/abstractcore/blob/main/docs/installation.md#deprecated-aliases).
  `abstract3d` now comes with AbstractCore in every profile, pinned at 0.3.1.
- **Recommendations for every capability** (AbstractCore 2.19.0).
  `abstractcore models recommendations` shows the recommended model for text, image input, speech
  output, speech input, image, video and music on every kind of machine (`--host`: this one), with
  the engine, the download size, the memory need and whether it fits. On Apple silicon the fit
  estimate follows the measured GPU memory limit (about 75% of unified memory by default). The text
  tiers are unchanged: Qwen3.5 9B below 24 GB (on an 8 GB Mac it reads as tight, with a small context), Qwen3.8 27B
  from 24 GB, Qwen3.8 Flash-Next from 128 GB. A model that runs only with a small context, such as
  Qwen3.8 27B on a 24 GB Mac, says so and prints the `sudo sysctl iogpu.wired_limit_mb=…` command
  that gives it more (20480 on 24 GB, 114688 for Flash-Next on 128 GB); nothing runs it for you.
  The recommended image model is memory-gated: on an 8 GB Mac the gateway's first-run guide shows
  it as not available here, with the reason, and a saved image or video route that does not fit is
  flagged. See AbstractCore's
  [Recommended models](https://github.com/lpalbou/abstractcore/blob/main/docs/recommended-models.md).
- **Faster video by default** (AbstractVision 0.3.31). Each Wan2.2 model has its own
  speed-oriented default size: 832x480 (TI2V-5B: 121 frames at 24 fps; T2V-A14B and I2V-A14B: 81
  frames at 16 fps), and the video is decoded in overlapping tiles, so the decode no longer sets the
  memory peak. Measured on Apple silicon (MLX peaks at 832x480 with tiled decode), TI2V-5B needs
  about 16.3 GiB for text-to-video and 16.6 GiB for image-to-video (about 60 GiB at the previous
  1280x704 default), so the recommended video route is written on Macs with 32 GB of unified memory
  or more, and a 24 GB Mac is told the GPU memory limit that makes it fit. T2V-A14B and I2V-A14B
  (about 38.3 and 38.4 GiB, measured) fit a 48 GB Mac once its GPU memory limit is raised. Pass `width`, `height`, `num_frames`, `fps` and `steps` for
  another size. The memory figures are AbstractVision/mlx-gen's measurements (the engine keeps the
  text encoder and VAE in memory), not the model's own requirement.
- **Left and Right switch screens in both terminal consoles** (`abstractgateway-console` 0.11.1,
  `abstractcore-console` 0.4.1): the previous or next screen in browse mode, wrapping at both ends,
  like `Ctrl+P` / `Ctrl+N`. A focused element that uses the arrows keeps them: a text field moves
  its caret, a list or tabs bar changes its selection, a dialog keeps every key, and a focused
  scrolling pane scrolls.

### Documentation

- **[Upgrade](docs/install.md#upgrade)**: upgrading everything, the gateway only, from the consoles
  or the menu-bar icon, restarting the gateway, upgrading the apps and checking versions. README and
  Getting started lead with an **Install** section: the Mac package and the one-line commands.

## [0.6.1] - 2026-09-28

Every terminal command lands on your PATH, AbstractCode's terminal client says how to sign in, and
Run now explains itself the same way in every client.

### Changed

- **The installer puts every command line on PATH by default**, in one folder, uv's tool bin
  directory (`~/.local/bin` on macOS and Linux, `%USERPROFILE%\.local\bin` on Windows), next to
  `abstractgateway`:
  - AbstractCode's terminal client, `abstractcode`, is built whenever the terminal console is, with
    the same cargo. `--no-code-cli` (`-NoCodeCli`) skips it; a failed build never fails the install.
    With `--no-console` it is built only when a cargo of Rust 1.87 or later already exists.
  - The library commands come from the gateway's own environment: AbstractCore's (`abstractcore`,
    `abstractcore-config`, `abstractcore-chat`, `abstractcore-endpoint` and its apps `summarizer`,
    `extractor`, `judge`, `intent`, `deepsearch`, also as `abstractcore-<app>`), `abstractvoice`,
    `abstractvoice-prefetch`, `abstractvision` and `abstractmusic`. `--no-core-cli` (`-NoCoreCli`)
    leaves them out.
  - A package's commands come all together or not at all: when another program already has one of
    its names, that package is left out with a warning naming the file, and the rest installs.
  - `--with-code-cli` and `--with-core-cli` stay accepted (they are the default now).
  - The summary lists every command with what it does (`abstractgateway-config`: the gateway's
    admin command). See [Commands you get](docs/install.md#commands-you-get).
- **Signing AbstractCode's terminal client in.** The summary prints
  `Sign in (terminal, once): abstractcode login --token <token>` with your admin token, then
  `abstractcode`, and the way without a token on the gateway's computer,
  `abstractgateway apps tui-command code`. The installer never saves the token for you. Started
  without a sign-in, `abstractcode` 0.7.1 says so and prints the same lines instead of opening
  with an empty workflow.
- **Terminal apps share one folder with the gateway** (AbstractGateway 0.7.1). The console's
  **Apps** page installs and updates `abstractcode` in the same folder as the installer, so it runs
  by name. A re-run of the installer keeps an `abstractcode` newer than its pin. On Windows,
  `install.ps1` builds `abstractgateway-console` and `abstractcode` into `%USERPROFILE%\.local\bin`
  (an existing copy in `%USERPROFILE%\.cargo\bin` is left in place).
- **Uninstall** removes `abstractcode` like the console, and also the copy older gateways put in
  `<data dir>/apps/bin` (removing that folder when it is empty; other files there are kept).

### Added

- **Run now reads the same everywhere** (ui-kit 0.1.16, Observer 0.2.1, Assistant 0.9.1,
  AbstractCode terminal 0.7.1 and web 0.6.1). Every client draws Run now with the same play-in-a-circle icon and explains
  it with the same text: it runs the automation once now instead of waiting; the next scheduled run
  keeps its time (or starts right after this run if its time comes first); it does not count toward
  a run limit; it works while paused, which stays paused; and it is not available while a run is in
  progress. Pause, Resume, Stop, Edit, Archive and Discuss carry the same kind of hint. See
  [Automations](docs/automations.md).

### Changed (pins)

- **abstractgateway 0.7.1** (was 0.7.0): terminal apps in the uv tool bin folder.
- **abstractassistant 0.9.1** (was 0.9.0): the shared Run now icon and hints.
- npm: **@abstractframework/observer 0.2.1** and **@abstractframework/code 0.6.1** (both with the
  shared Run now hints, ui-kit 0.1.16).
- crates.io: **abstractcode 0.7.1** (sign-in report, "not signed in" state, Run now line).
- Unchanged: abstractcore 2.18.0, AbstractRuntime 0.7.1, abstractagent 0.3.17, abstractvoice 0.13.0,
  abstractskill 0.3.0, AbstractMemory 0.3.0, abstractsemantics 0.0.5, abstractvision 0.3.30,
  abstractmusic 0.1.15, flow 0.4.0, continuum 0.4.0, entity 0.3.0, `abstractgateway-console` 0.11.0,
  `abstractcore-console` 0.4.0 and `abstracttui` 0.6.0.

## [0.6.0] - 2026-09-28

Remote and headless machines work like a Mac: one address and one SSH tunnel reach the console, the
API and every browser app; every client finds the local gateway on its own; AbstractCode creates and
runs automations; history replay keeps whole messages up to 50,000 tokens and never cuts one.

### Added

- **Browser apps open through the gateway at `/apps/<app>/`** (AbstractGateway 0.7.0). Flow, Code,
  Observer, Continuum and Entity are served on the gateway's own address (HTTP, server-sent events
  and WebSocket), signed in with the app's gateway session, so a LAN address, a reverse proxy or one
  SSH tunnel reaches them all. The apps listen on `127.0.0.1` by default. The installer summary's
  `Apps:` line and the docs point to `<gateway>/apps/<app>/`; the console's **Apps** page installs
  and opens them. Running an app on its own with `npx … --gateway-url <url>` is the advanced
  alternative (`Standalone:` line).
- **Local gateway pointer.** After the health check the installer writes
  `~/.abstractframework/gateway.json` (Windows: `%USERPROFILE%\.abstractframework\gateway.json`),
  mode 0600: the gateway's loopback URL, port and data directory, never a token. The Assistant (the
  macOS app included), both terminal consoles, AbstractCode's terminal client and the browser apps'
  servers read it to find a gateway on a port other than 8080, and follow it when the gateway moves.
  The installer writes it for the install it just made, a custom `--data-dir` included (replacing a
  pointer that names another data directory); `abstractgateway serve` then keeps it current under
  its ownership rule. The uninstaller deletes it when it names the uninstalled data directory.
- **Automations in AbstractCode** (`abstractcode` 0.7.0, `@abstractframework/code` 0.6.0). In the
  terminal client, `/automations` lists and opens automations (runs as chat pairs, waits that need
  you, the folder, pause/resume, run now, stop, revise, archive, Discuss) and `/schedule` creates
  one; the browser client has the same in its **Automations** sidebar section. See
  [Automations](docs/automations.md).
- **Start at login from the consoles.** Both the web console (Gateway card, last setup step) and the
  terminal console (F3, the Finish step) have a **Start at login** switch that changes the login item
  without restarting the gateway.
- **The terminal console on a headless machine** (`abstractgateway-console` 0.11.0): a Network
  screen that shows the saved and the running setting and offers the restart, Apps that give the link
  and the tunnel command instead of opening a browser, voice and engine states, and the local
  gateway pointer. Neither terminal console tries to open a browser on a machine without a display.
- `--ask-wait SECONDS` (Windows: `-AskWait`) sets how long a timed question waits (default 25, at
  most 25). `--console-wait` remains as an alias.

### Changed

- **One flag for the gateway address: `--gateway-url`** in every app and terminal client
  (`--url` for the gateway terminal console and `--gateway` for AbstractCode remain as aliases). The
  installer summary and the docs use it; with `--with-apps` the installer prints
  `npx -y @abstractframework/<app>@<version> --gateway-url <gateway>` for all five apps.
- **Start at login is asked whenever a person is at a terminal**, not only with `--interactive`:
  `curl … | sh` asks it on your terminal (`/dev/tty`), Enter = yes. Nobody answering within
  `--ask-wait`, an install without a terminal (a script, CI, a provisioning tool) and `--yes` keep
  the previous choice on a re-run and leave start at login **off** on a first install (it was on);
  the summary then says how to turn it on: the **Start at login** switch in either console, or
  `abstractgateway service enable`. A re-run reads the login item's own state, so a change made
  with a console's switch is kept. `install.ps1` asks the same question on an interactive console
  (it registered the login entry without asking). `--interactive` waits for answers without a time
  limit; `--no-service` still asks nothing.
- **On a remote or headless session** (SSH, or Linux without a display) with a terminal, the
  installer offers the terminal console at the end ("Press Enter within 25 s"), signed in; nobody answering skips it, so automation never blocks.
  Over SSH it no longer opens a browser on the remote machine. `--no-open` skips both.
- **History replay keeps whole messages up to 50,000 tokens** (AbstractRuntime 0.7.0): growing
  automations, session chats, run chat, the docs assistants and entity visits replay the newest whole
  turns up to 50,000 tokens. No message is cut; the former 40-message, 24,000-character and
  per-message caps are gone. Each run records how many earlier messages were not replayed, and the
  clients say so.
- **Voice says what it can do** (AbstractVoice 0.13.0, AbstractCore 2.18.0). Voice listings name
  the providers that cannot run here and why, instead of an empty list; cloud voice providers are
  listed as needing a key until one is configured; a capability route whose engine is not installed
  reports `engine_missing` with the install command; an OpenAI key saved in the Providers screen
  reaches voice. The installer adds local voice to every install profile: Supertonic text-to-speech
  and Whisper speech-to-text (`abstractvoice[supertonic,stt]`), both CPU, from prebuilt wheels
  (skipped where no wheels exist: musl Linux / Alpine, macOS before 13; Whisper on Windows ARM64).
  Voice never fails an install: where its packages do not install the gateway is installed without
  it. The summary's `Voice:` line says what was installed, and a re-run that adds voice restarts the
  gateway to load it.
- **Observer: Edit opens the form, and a calmer Automations page** (`@abstractframework/observer`
  0.2.0). A row's **Edit** opens the automation's edit form at once, prefilled (title, task,
  interval, context, tools); action buttons carry icons; a workspace folder can be browsed from the
  browser; **Discuss** opens a chat with a fork of the automation; a run's **Ask** chat sends the
  whole conversation.
- **Apple silicon model fits account for the GPU memory limit** (AbstractCore 2.18.0): a model that
  fits once macOS raises its limit reads `needs_gpu_limit` with the exact command.

### Security

- **DNS-rebinding protection in the browser apps**: an app treats a browser as on this machine only
  when both its address and the page's host are loopback, so a rebinding page can neither reveal a
  folder nor change the gateway address. Continuum's local-only pages answer on `localhost` or
  `127.0.0.1` only. The gateway's app proxy refuses requests with another origin or an invalid host.
- **Server-held keys are spent only for authenticated requests** (AbstractCore 2.18.0): with a
  saved or environment OpenAI key, unauthenticated requests to the AbstractVoice audio routes, the
  audio and vision discovery routes, OpenAI-backed vision generation and the capability discovery
  routes get `401`, also with `ABSTRACTCORE_SERVER_ALLOW_UNAUTHENTICATED=1`; an explicit
  `X-AbstractCore-Provider-API-Key` is spent instead. The music route follows the same rule while
  the server holds a music backend key.
- The local gateway pointer is written without following links, with mode 0600, and readers reject
  a pointer that other users can write.

### Changed (pins)

- **abstractgateway 0.7.0** (was 0.6.0): apps through `/apps/<app>/`, the local gateway pointer,
  start at login from the consoles, cloud voice providers listed, the history window on every chat
  route, and the terminal console 0.11.0.
- **abstractcore 2.18.0** (was 2.17.0): `engine_missing`, `needs_gpu_limit`, the saved OpenAI key
  for voice, the key guards above, and `abstractcore-console` 0.4.0.
- **AbstractRuntime 0.7.1** (was 0.6.0): the 50,000-token history window, recorded in each run;
  images in replayed history stay images, and an image counts as a flat 512 tokens in the window.
  Library callers of `session_chat_messages` and `automation_timeline_messages` should read its
  changelog's Breaking note.
- **abstractagent 0.3.17** (was 0.3.16): ReAct sends the runtime's history window when the host
  asks for it.
- **abstractvoice 0.13.0** (was 0.12.0): engine status and unavailable-provider reasons, Qwen3-ASR
  on Transformers 5.x, Qwen3-TTS predictor and sampler flags.
- **abstractassistant 0.9.0** (was 0.8.0): the macOS app finds a gateway through the local gateway
  pointer; automation cards say their state in words.
- npm: **@abstractframework/flow 0.4.0**, **code 0.6.0**, **observer 0.2.0**, **continuum 0.4.0**
  and **entity 0.3.0**, all served through the gateway at `/apps/<app>/` and taking
  `--gateway-url`.
- crates.io: **abstractgateway-console 0.11.0**, **abstractcore-console 0.4.0** and
  **abstractcode 0.7.0**.
- The pins apply to the base install and to the `apple` / `gpu` extras. Unchanged:
  abstractskill 0.3.0, AbstractMemory 0.3.0, abstractsemantics 0.0.5, abstractvision 0.3.30,
  abstractmusic 0.1.15 and `abstracttui` 0.6.0.

## [0.5.0] - 2026-09-27

Automations, a terminal console installed by default, and a headless setup path: installing and
configuring AbstractFramework on a remote Linux server without a browser works like it does on a Mac.

### Added

- **Automations v1.** Run a workflow or the gateway's default agent again and again on a fixed UTC
  interval or on request, read every run as a chat turn, and be notified only when a run asks for
  you or fails. Create and manage them in the Assistant (session switcher, **Automations** tab), the
  Observer (**Launch → Automate**, **Automations** page) or from a workflow's automation defaults in
  the Flow editor. See [Automations](docs/automations.md).
- **The terminal console is installed by default.** The installer builds `abstractgateway-console`
  with cargo next to the `abstractgateway` command. On macOS and Linux, when cargo is missing or
  older than Rust 1.87, it adds Rust with rustup, user-scoped (`~/.rustup`, `~/.cargo`, about
  600 MB, shell profile untouched); Windows builds it when Rust is already installed. The build
  needs a C compiler; without one, or if it fails, the installer says why and continues.
  `--no-console` (`-NoConsole`) skips it; `--with-console` is accepted and has no effect. The
  uninstaller removes the console it built and keeps Rust.
- **Both consoles in the installer summary.** The summary shows the web console link and the
  terminal console command, `abstractgateway-console --url <gateway> --token-file <data dir>/auth/bootstrap-admin-token`:
  the token is read from the gateway's data dir and never appears on the command line or in the
  environment.
- **Headless or remote machine** ([Install](docs/install.md#headless-or-remote-machine)): configure
  the gateway from the terminal console on the server, or tunnel the web console over SSH.
- **The terminal console matches the web console** (`abstractgateway-console` 0.10.0): the setup
  guide for a headless first run (Connection, Setup, Engines, Providers, Routes, Models, Apps,
  Review), twelve screens including **Setup** and **A Apps**, the **F2** docs assistant, the **F3**
  host panel, every sandbox mode, entity summon and workflow import, with the same admin rules.
  `abstractcore-console` 0.3.0 adds Hugging Face search, parallel downloads, engine start/stop and
  a video filter to the shared Models and Engines screens.
- **Recommended defaults fit the machine** (AbstractCore 2.17.0): every recommended route is written
  only where its engine runs, and a route this computer cannot run says why. Video joins the model
  catalog and the recommendations (MLX-Gen Wan2.2 TI2V-5B on Apple silicon with enough memory), and
  the web console has a **Video** filter and card.

### Changed

- **App hints use launch flags.** With `--with-apps`, the installer prints
  `npx -y @abstractframework/flow@<version> --gateway-url <gateway>` (Continuum likewise); Code,
  Observer and Entity take a gateway other than `http://127.0.0.1:8080` on their sign-in screen.
  `--with-code-cli` prints `abstractcode --gateway <gateway>`.

### Changed (pins)

- **abstractgateway 0.6.0** (was 0.5.1): the Automations API, run lists attributed to automations,
  web console video and host-aware routes, and the terminal console 0.10.0.
- **abstractcore 2.17.0** (was 2.16.1): host-aware recommended defaults, video models and routes,
  `route_unavailable` on routes this computer cannot run, a voice-clone fix for local engines.
- **AbstractRuntime 0.6.0** (was 0.5.1): the durable automation controller and its occurrences.
- **abstractassistant 0.8.0** (was 0.7.0): automations in the session switcher (schedule a
  conversation, read runs as a chat, answer waiting runs, discuss a run); it finds a gateway the
  installer moved off a busy port 8080.
- **abstractvoice 0.12.0** (was 0.11.4): Qwen3-TTS checkpoint selection, directed speech and a
  steadier codebook predictor.
- **abstractvision 0.3.30** (was 0.3.29): unloading an MLX-Gen model returns its memory to the
  operating system.
- npm: **@abstractframework/flow 0.3.22** (automation defaults on workflows) and
  **@abstractframework/observer 0.1.14** (Automate mode and the Automations page).
- crates.io: **abstractgateway-console 0.10.0** and **abstractcore-console 0.3.0**.
- The pins apply to the base install and to the `apple` / `gpu` extras. Unchanged:
  abstractagent 0.3.16, abstractskill 0.3.0, AbstractMemory 0.3.0, abstractsemantics 0.0.5,
  abstractmusic 0.1.15, @abstractframework/code 0.5.0, continuum 0.3.2, entity 0.2.2,
  `abstractcode` 0.6.0 and `abstracttui` 0.6.0.

### Documentation

- **Automations guide** ([docs/automations.md](docs/automations.md)): how automations work, creating
  them from each client, two worked examples, managing them, notifications and typed waits, restart
  safety, limits and troubleshooting. A discussion about a run works in its own folder with the
  automation's folder mounted read-only.

## [0.4.2] - 2026-09-27

A patch release for the uninstaller and two package updates.

### Fixed

- **Uninstall stops the whole gateway before deleting.** Removing the login item does not wait for
  the gateway to exit, and some of its children (an entity's own-time loop, model downloads, the
  apps it started, the tray) kept writing into the data dir, so the uninstall failed with
  "Directory not empty". The uninstaller now waits up to 20 s for the whole gateway process tree to
  exit, then stops what is left and says which processes it stopped.
- **Every deletion is verified.** Each location is deleted, retried while something re-creates it,
  then checked; a folder that cannot be deleted (or comes back) stops the uninstaller with a
  listing of what remains and the programs holding it. The failure text advises running the
  uninstaller again, never the installer.
- **`--purge` removes all your local data**: besides the gateway data dir, its login-item logs and
  its download cache, it removes the Assistant's sessions, snapshots and preferences
  (`~/.abstractassistant`, the macOS preferences file and the cached preferences) and
  AbstractCode's login and preferences (`~/.abstractcode`). Model weights and shared caches are
  kept and named. The purge question names what it deletes; `--print` lists each command; a
  second run prints "nothing to do". `install.sh` accepts `--yes`.
- **Uninstall safety**: `--purge` refuses (exit 2, nothing changed) a data dir that is the root,
  your home folder or any folder above it, and a hand-given `--data-dir` that is not a gateway data
  dir (for example `~/Library` or `~/Documents`). A process is stopped only when it runs from this
  install's tool environment or is one of this data dir's apps; a stale pid file is left alone.
  `--data-dir` is made absolute once, and paths are resolved before the mount guard
  (`/tmp` vs `/private/tmp`, a linked home).
- The one-line uninstaller and the installer package's "Uninstall AbstractFramework.command" both
  carry these fixes. Known Linux limits: BusyBox `ps` (Alpine) lacks the columns the process scan
  reads, so only the systemd stop applies there; a relative `XDG_CACHE_HOME` is used as given.

### Changed (pins)

- **abstractagent 0.3.16** (was 0.3.15): the announced-tool-use text heuristic added in 0.3.15 is
  removed; the loops behave as in 0.3.14 plus the CodeAct/MemAct crash fix from 0.3.15.
- **abstractassistant 0.7.0** (was 0.6.1): the session list and transcripts come from the gateway;
  local files are a rebuildable cache. The first launch moves sessions the gateway does not know to
  `sessions-legacy/` and deletes nothing. The list shows your own sessions by default, with an
  "All gateway sessions" toggle.
- The pins apply to the base install and to the `apple` / `gpu` extras
  (`abstractassistant[apple|gpu]==0.7.0`). Unchanged: abstractgateway 0.5.1, abstractcore 2.16.1,
  AbstractRuntime 0.5.1, abstractskill 0.3.0, AbstractMemory 0.3.0, abstractsemantics 0.0.5,
  abstractvoice 0.11.4, abstractvision 0.3.29, abstractmusic 0.1.15, the browser apps, `abstractcode`
  0.6.0 and `abstractgateway-console` 0.9.0.
- Container images are unchanged: `ghcr.io/lpalbou/abstractgateway:0.5.1` and
  `ghcr.io/lpalbou/abstractcore-server:2.16.1`.

## [0.4.1] - 2026-09-26

A patch release for local MLX models and long-running flows.

### Changed (pins)

- **AbstractRuntime 0.5.1** (was 0.5.0): a wait is resumed at most once. A flow whose Agent or
  subflow node waits on a child could run that child twice when the child finished exactly as the
  runner ticked, doubling the run's time and tokens; a racing second resume is refused with a
  typed `StaleResumeError`.
- **abstractcore 2.16.1** (was 2.16.0): MLX prompts are rendered by the model's own chat template
  on every MLX lane (mlx-lm, native MTP, vision, JSON-constrained). Earlier turns keep their tool
  calls, tool results are rendered as the template renders them, and the generation prompt opens
  thinking when the template does; agent loops on Qwen3.x MLX builds with thinking on used to stop
  at the third iteration with a one-sentence announcement and no tool call. A malformed tool-call
  argument in the history never disables that renderer, and each response's metadata names the
  renderer used. Prompt-cache artifacts rendered by the previous renderer are rebuilt, not reused.
- **abstractagent 0.3.15** (was 0.3.14): fixes a crash in 0.3.13 and 0.3.14 (CodeAct and MemAct
  raised `NameError` when a delegated agent's profile set `thinking`). A reply that announces tool
  use without calling a tool, or whose tool calls could not run, is re-prompted once with the
  failed reply quoted, and ends with `stop_reason.code = "no_tool_call"` rather than being
  published as the answer; the long-reply nudge is bounded to once per step.
- **abstractgateway 0.5.1** (was 0.5.0): requires the three packages above; when two runner paths
  race to resume the same parent, the losing attempt is logged at debug level instead of as an
  error.
- **abstractassistant 0.6.1** (was 0.6.0): the Settings window opens inside the screen; the
  default screen edge gap is 12 px.
- The pins apply to the base install and to the `apple` / `gpu` extras
  (`abstractgateway[apple|gpu]==0.5.1`, `abstractassistant[apple|gpu]==0.6.1`); the bootstrap
  scripts install `abstractgateway[<profile>,tray]==0.5.1`. Unchanged: abstractskill 0.3.0,
  AbstractMemory 0.3.0, abstractsemantics 0.0.5, abstractvoice 0.11.4, abstractvision 0.3.29,
  abstractmusic 0.1.15, the browser apps (flow 0.3.21, code 0.5.0, observer 0.1.13,
  continuum 0.3.2, entity 0.2.2), `abstractcode` 0.6.0 and `abstractgateway-console` 0.9.0.
- Container images released with it: `ghcr.io/lpalbou/abstractgateway:0.5.1` (and `0.5.1-gpu`)
  and `ghcr.io/lpalbou/abstractcore-server:2.16.1`.

### Changed

- The dev build (`scripts/build.sh`) installs the sibling kit packages an app takes from npm
  (app-server, ui-kit, panel-chat, monitors) from local packs of the checkouts, so an app builds
  locally even when its kit floor is ahead of the registry. The manifests and lockfiles are left
  untouched.

## [0.4.0] - 2026-09-26

A feature release of the whole framework. The gateway picks the agent workflow for AbstractCode
and the Assistant, AbstractCode can browse the conversation's workspace, the gateway serves a
curated skill shelf, replies stream live into every client, the console opens the Assistant
already signed in, and every app has an About dialog. Ejecting a model frees its memory from the
whole gateway process. This release replaces the 0.3.3 matrix, which was prepared but never
published.

### Changed (pins)

- **abstractgateway 0.5.0** (was 0.4.3 on PyPI): the default agent workflow setting
  (`agents.default_workflow`, used by AbstractCode and the Assistant, changeable in the console or
  with `abstractgateway config set`), the conversation workspace routes (browse and preview files,
  with a built-in deny list for credential folders and the gateway data folder), the skill shelf
  seeded from `abstractskill`, opening the Assistant signed in from the console, live replies
  (`agents.streaming_default`), `GET /about`, the same-machine rule behind the app proxies, and
  About in the web console and the terminal console. Ejecting a model frees its memory from the
  whole gateway process and the memory figures show what the process really holds; gateways
  started with an earlier version must be restarted once to reclaim memory already held. The
  trust-proxy switch saved in the console now wins over `ABSTRACTGATEWAY_TRUST_PROXY`, which only
  applies while nothing is saved.
- **abstractcore 2.16.0** (was 2.15.2 in 0.3.2): framework identity for About screens
  (`abstractcore.utils.identity`), process-wide model eject and memory reporting, embeddings
  eject and reload, live-reply telemetry for MLX, and streamed and non-streamed replies that split
  thinking from the answer the same way.
- **AbstractRuntime 0.5.0** (was 0.4.35): live replies (`_runtime.stream`), workspace
  built-in deny list, deferred model ejects with diagnostics.
- **abstractagent 0.3.14** (was 0.3.13): delegated sub-agents inherit the live-reply switch.
- **abstractskill 0.3.0** (new pin): the curated skill shelf ships inside the package.
- **abstractassistant 0.6.0** (was 0.5.0): opens signed in when launched from the gateway
  console, a workflow selector that follows the gateway default, live replies, About, and window
  defaults.
- The pins apply to the base install and to the `apple` / `gpu` extras
  (`abstractgateway[apple|gpu]==0.5.0`, `abstractassistant[apple|gpu]==0.6.0`); the bootstrap
  scripts install `abstractgateway[<profile>,tray]==0.5.0`. Unchanged: AbstractMemory 0.3.0,
  abstractsemantics 0.0.5, abstractvoice 0.11.4, abstractvision 0.3.29, abstractmusic 0.1.15.
- Browser apps released with it (`--with-apps`, `npx`): `@abstractframework/flow` 0.3.21,
  `@abstractframework/code` 0.5.0, `@abstractframework/observer` 0.1.13,
  `@abstractframework/continuum` 0.3.2 and `@abstractframework/entity` 0.2.2, built on
  `@abstractframework/ui-kit` 0.1.12, `@abstractframework/app-server` 0.1.10 and
  `@abstractframework/panel-chat` 0.1.17.
- Terminal tools released with it: `abstractcode` 0.6.0 and `abstractgateway-console` 0.9.0
  (`--with-code-cli`, `--with-console`); `abstractcore-console` 0.2.0 and `abstracttui` 0.6.0 are
  unchanged.
- Container images released with it: `ghcr.io/lpalbou/abstractgateway:0.5.0` (and `0.5.0-gpu`)
  and `ghcr.io/lpalbou/abstractcore-server:2.16.0`.

### Documentation

- New [Agent sessions](docs/agent-sessions.md) page: the gateway's default agent workflow and how
  AbstractCode and the Assistant follow it, the conversation workspace (browse and preview from
  AbstractCode, the built-in deny list for credential folders and the gateway data folder), the
  curated skill shelf, live replies, and opening the Assistant signed in from the console.
- [Architecture](docs/architecture.md) adds diagrams of how a turn flows, the live-reply lane and
  the framework identity flow, plus the app proxies' forwarded-address rule and model eject.
- [CONTRIBUTING](CONTRIBUTING.md) documents the framework identity rule
  (`identity/abstractframework.json` and `scripts/check_identity_sync.py`).
- [Agent Skills](docs/guide/agent-skills.md) describes the shipped skills support; FAQ,
  Troubleshooting, Configuration and Glossary cover the new settings; gateway examples use launch
  flags (`serve --data-dir`, `network set --allowed-origins`).

## [0.3.2] - 2026-09-25

A patch release: installing the Assistant and the engines works when the data folder path
contains a space (such as the macOS Application Support folder), and the default MLX model id
names a published repository.

### Changed (pins)

- **abstractcore 2.15.2** (was 2.15.1; the default MLX model id names a published repository),
  **AbstractRuntime 0.4.35** (was 0.4.34) and **abstractgateway 0.4.3** (was 0.4.2; installing the
  Assistant and engines works when the data folder path contains a space, such as the macOS
  Application Support folder; the console page carries no maintainer comments), in the base
  install and in the `apple` / `gpu` extras (`abstractgateway[apple|gpu]==0.4.3`). The bootstrap
  scripts install `abstractgateway[<profile>,tray]==0.4.3`. The other pins are unchanged:
  abstractagent 0.3.13, AbstractMemory 0.3.0, abstractsemantics 0.0.5, abstractvoice 0.11.4,
  abstractvision 0.3.29, abstractmusic 0.1.15, abstractassistant 0.5.0. Unchanged too:
  `abstractgateway-console` 0.8.0, ui-kit 0.1.11 and the browser apps flow 0.3.20, code 0.4.2
  and observer 0.1.12.
- Browser apps released with it (`--with-apps`, `npx`): `@abstractframework/continuum` 0.3.1
  (was 0.3.0) and `@abstractframework/entity` 0.2.1 (was 0.2.0).
- Container images released with it: `ghcr.io/lpalbou/abstractgateway:0.4.3` (and `0.4.3-gpu`)
  and `ghcr.io/lpalbou/abstractcore-server:2.15.2`.

### Documentation

- New [Troubleshooting](docs/troubleshooting.md) page (installer blocked by macOS, sign-in links,
  ports, network access, providers), and root `CONTRIBUTING.md`, `SECURITY.md`,
  `CODE_OF_CONDUCT.md` and `ACKNOWLEDGEMENTS.md`.
- [Install](docs/install.md) states the one-time **Open Anyway** step for the unsigned Mac
  installer as part of the install, lists every installer option, and documents the gateway's
  Network setting (`abstractgateway network`). `service install` examples no longer pass `--host`,
  which would store `localhost` over a chosen Network mode.
- [Architecture](docs/architecture.md) has a Mermaid component diagram of the released packages.
- README and docs link to each component's GitHub repository.
- `llms-full.txt` now carries the pages the docs index links, including Troubleshooting and the
  installer implementation plan, and no longer includes backlog items or the Agent Skills research
  notes. `python scripts/gen_llms_full.py --check` fails when it is stale or when a docs page is
  missing from the index.

## [0.3.1] - 2026-09-24

A patch release that pins abstractcore 2.15.1 and abstractgateway 0.4.2: download cancels are
recorded and a download that stops on its own says why; the "may not fit" warning states the
totals it compared; one Install button per app; the Assistant appears as an app.

### Changed (pins)

- **abstractcore 2.15.1** (was 2.15.0), **abstractgateway 0.4.2** (was 0.4.1) and
  **AbstractRuntime 0.4.34** (was 0.4.33; abstractgateway 0.4.2 requires it, and it passes who asked
  for a download cancel to AbstractCore), in the base install and in the `apple` / `gpu` extras
  (`abstractgateway[apple|gpu]==0.4.2`). The bootstrap scripts install
  `abstractgateway[<profile>,tray]==0.4.2`. The other pins are unchanged: abstractagent 0.3.13,
  AbstractMemory 0.3.0, abstractsemantics 0.0.5, abstractvoice 0.11.4, abstractvision 0.3.29,
  abstractmusic 0.1.15, abstractassistant 0.5.0. Unchanged too: `abstractgateway-console` 0.8.0
  and the browser apps (continuum 0.3.0, entity 0.2.0, flow 0.3.20, code 0.4.2, observer 0.1.12).
- Container images released with it: `ghcr.io/lpalbou/abstractgateway:0.4.2` (and `0.4.2-gpu`)
  and `ghcr.io/lpalbou/abstractcore-server:2.15.1`.

### What the new pins bring

- **Downloads.** A download that stops on its own is never reported "cancelled": a cancel records
  who asked for it (console, API, CLI, another process), and a download that ends says why in one
  plain sentence (a dropped connection, a Hub error, a full disk, a restart). The download stops
  when the process that started it exits. In the console, a stray click no longer cancels a
  download: Cancel asks first ("Stop this download?").
- **Fit warning.** A model's "may not fit" warning states the two totals its verdict compared: the
  total need (weights plus working memory and cache) and the memory a model can use (the ceiling
  minus the part kept free for the system).
- **Apps.** Each app card has one **Install** button; the card then offers **Open** (and **Open in
  Terminal** for Code, whose install brings the terminal app along).
- **The Assistant is an app.** AbstractAssistant, the desktop menu-bar app, has its own card in
  the gateway console: install it and open it from there (on the gateway's computer).

## [0.3.0] - 2026-09-24

A Mac install that needs no Terminal knowledge (a `.pkg` or a double-click `.command`, and an
uninstaller), install failures explained in plain words, and the meta-package pins abstractcore
2.15.0 and abstractgateway 0.4.1.

### Changed (pins)

- **abstractcore 2.15.0** (was 2.14.0) and **abstractgateway 0.4.1** (was 0.3.0; 0.4.0 was never
  published), in the base install and in the `apple` / `gpu` extras
  (`abstractgateway[apple|gpu]==0.4.1`). The bootstrap scripts install
  `abstractgateway[<profile>,tray]==0.4.1` and, with `--with-console`, `abstractgateway-console`
  0.8.0 (was 0.7.0). The other pins are unchanged: AbstractRuntime 0.4.33, abstractagent 0.3.13,
  AbstractMemory 0.3.0, abstractsemantics 0.0.5, abstractvoice 0.11.4, abstractvision 0.3.29,
  abstractmusic 0.1.15, abstractassistant 0.5.0.
- Browser apps released with it (`--with-apps`, `npx`): `@abstractframework/continuum` 0.3.0 (was
  0.2.0) and `@abstractframework/entity` 0.2.0 (was 0.1.0); flow 0.3.20, code 0.4.2 and observer
  0.1.12 are unchanged.
- Container images released with it: `ghcr.io/lpalbou/abstractgateway:0.4.1` and
  `ghcr.io/lpalbou/abstractcore-server:2.15.0`.
- Workspace scripts (`scripts/lib/packages.txt`): abstractgateway depends on abstractcore directly,
  so `deps.sh` and `build.sh` order it after abstractcore.

### Added

- **A Mac install that needs no Terminal knowledge.** `scripts/lib/build_macos_installer.sh`
  builds `AbstractFramework-Installer.pkg` (payload-free, "install for me only", no password) and
  `AbstractFramework-Installer-macOS.zip` (`Install AbstractFramework.command` and
  `Uninstall AbstractFramework.command`). Both open the same `install.sh` in Terminal with a
  banner, so every step stays visible and logged; the browser opens AbstractFramework, signed in,
  at the end. The script signs and notarizes the `.pkg` when given a Developer ID
  (`AF_PKG_SIGN_IDENTITY`, `AF_NOTARY_PROFILE`); without one it says the build is unsigned.
- **`scripts/uninstall.sh`**: asks before removing anything, removes the login item, the running
  gateway and the gateway tool, and asks separately whether to delete your data (`--purge`) and,
  when the installer added uv, uv with its Python and download cache (`--remove-uv`, about
  2.5 GB after an Apple Silicon install). `--yes` runs without questions.
- **`install.sh --interactive`** asks whether to start AbstractFramework at login (default yes; a
  previous "no" is remembered) and, on `--uninstall`, the data and uv questions. Questions go to
  the terminal, so it works through `curl | sh`. Answering "no" after an earlier "yes" removes the
  login item and starts the gateway in the background.

### Changed

- **Every install failure says what to do next, in plain words.** `install.sh` checks internet
  access to PyPI before changing anything (naming the proxy when one is set), recognises a
  connection that drops mid-install, stops on folders it cannot write (with the exact
  `sudo chown` fix), restarts itself natively when Terminal runs under Rosetta on Apple Silicon
  (and explains the Terminal setting when piped), warns on macOS older than 13, and says why an
  Apple Silicon Mac on macOS 13 gets the light profile. `install.ps1` has the same network check
  and messages.
- **Re-runs repair and stay quiet.** A gateway command that no longer starts (an interrupted or
  damaged install) is reinstalled in place; a registered, running, unchanged login item is left
  alone instead of restarted; an already-configured shell profile no longer produces a
  `uv tool update-shell` warning. The health wait is 180 s (the first start loads the engines) with
  a progress line every 15 s.
- **The gateway's Network setting decides where it listens, not the installer.** `install.sh` and
  `install.ps1` pass only `--port` to `abstractgateway service install`, so re-running the
  installer keeps a "Local network" choice. Without a login
  item (background mode) they store the setting first (`abstractgateway network set localhost
  --port N` when nothing is stored; a stored mode is kept and only the port aligned) and start plain
  `abstractgateway serve`. Gateways without the `network` command keep the old
  `serve --host 127.0.0.1 --port N`. The login item itself runs plain `serve` from
  abstractgateway 0.4.1.
- The installer ends with a short plain-language summary (where AbstractFramework is, that it
  starts at login, the menu-bar icon, how to remove it) before the technical details.
- `docs/install.md` is rewritten from a non-technical user's point of view (download, what you
  will see, a table of every failure message and what to do, how to remove it); the one-line,
  options and profile material follows under "Advanced". README and getting-started match.
- **llama.cpp GGUF is back in the one-line install, without a compiler.** `install.sh` and
  `install.ps1` take `llama-cpp-python` from upstream's prebuilt wheels for every profile, light
  included: Metal 0.3.28 on Apple Silicon, CPU 0.3.35 on glibc Linux x86_64/aarch64 and Windows
  x64 (`--find-links` on the package page of abetlen's wheel index, `--constraints
  uv-constraints.txt`, `--no-build-package llama-cpp-python` so the PyPI sdist is never built).
  Where no wheel exists (Intel Mac, musl Linux, Windows on ARM) or the wheel install fails, the
  script installs without it and prints `GGUF (llama.cpp) skipped: no prebuilt wheel for this
  machine; re-run with --full after installing a C compiler`. The summary's `GGUF:` line says what
  was installed. `--full` builds llama.cpp from source, in the light profile too.

### Known limitations

These are unchanged from 0.2.1. The one-line installer is not affected by the first two: it
installs the gateway, not `abstractassistant`, and builds pure-Python source packages.

- A plain `pip install abstractframework` on Linux builds `evdev` from source (a C compiler and
  kernel headers), through `abstractassistant` 0.5.0 → `pynput`.
- `langdetect`, `antlr4-python3-runtime`, `encodec` and `transformers-stream-generator` are
  published as source only; they are pure Python and build without a compiler.
- `abstractframework[gpu]` on Linux needs glibc 2.35 or later (Ubuntu 22.04+): `mlx[cuda13]`,
  pulled by `abstractvision[all-gpu]` through `mlx-gen`, has only `manylinux_2_35` wheels.
- `AbstractFramework-Installer.pkg` is not signed with an Apple Developer ID: macOS asks you to
  allow it once (**Open Anyway** in **System Settings > Privacy & Security**). The one-line install
  is not affected.

## [0.2.1] - 2026-09-24

Patch release: the one-line install works on a machine without a C compiler, and the
meta-package pins abstractvoice 0.11.4. Everything else is unchanged from 0.2.0.

### Changed

- **abstractvoice 0.11.4** (was 0.11.3). It takes voice activity detection from
  `webrtcvad-wheels`, which ships prebuilt wheels for macOS arm64, Linux and Windows, instead
  of `webrtcvad`, which is source-only on PyPI and needs a compiler. This is the pin that made
  `pip install abstractframework[apple]` build `webrtcvad` from source. The other pins are
  unchanged: abstractgateway 0.3.0, abstractcore 2.14.0, AbstractRuntime 0.4.33.

### Fixed

- **One-line install needs no compiler.** On a Mac without Xcode Command Line Tools the gateway
  install failed building `webrtcvad` from source, and `llama-cpp-python`,
  `stable-diffusion-cpp-python` and `aec-audio-processing` would have failed next. `install.sh` and
  `install.ps1` now run `uv tool install` with `--with 'webrtcvad-wheels>=2.0.14'`, an overrides
  file (`uv-overrides.txt` in the gateway data directory) that drops `webrtcvad`, keeps `vllm` to
  Linux and leaves out the three compiled extras, plus `--no-build-package` for those packages so
  a missing wheel fails fast instead of starting a compiler. The install runs from the data
  directory and names the file relatively, because uv splits an `--overrides` value at whitespace
  (`Application Support`). On macOS, Linux and Windows the preflight says when no compiler is
  present, and that this is fine; the summary says what was skipped.

### Added

- **`--full` (Windows: `-Full`)** keeps the compiled extras (llama.cpp GGUF, stable-diffusion.cpp,
  echo cancellation) and builds them from source. It needs a C/C++ compiler and stops before
  installing when none is found.

## [0.2.0] - 2026-09-23

Install the framework with one line, sign in to the gateway console with a one-time link, and
manage local models and engines from the console, the terminal or the command line.

### Added

- **One-line install.** `scripts/install.sh` (macOS, Linux) and `scripts/install.ps1` (Windows 10
  22H2+ / 11, PowerShell 5.1 and 7) install uv and Python 3.12 when needed, install the pinned
  gateway as a uv tool (`abstractgateway[<profile>,tray]==0.3.0`, profile picked from the machine),
  register it to start at login (`abstractgateway service install`), start it on `127.0.0.1`,
  wait for `/api/health`, and open the console through a one-time sign-in link. No admin rights
  and no system Python are needed:

  ```bash
  curl -LsSf https://raw.githubusercontent.com/lpalbou/AbstractFramework/main/scripts/install.sh | sh
  ```

  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://raw.githubusercontent.com/lpalbou/AbstractFramework/main/scripts/install.ps1 | iex"
  ```

  Options: `--profile`, `--port`, `--with-apps` (Node.js through `nodejs-wheel`), `--with-ollama`,
  `--with-lmstudio`, `--with-console`, `--with-code-cli`, `--with-core-cli`, `--no-service`,
  `--no-open`, `--pin`, `--print` (dry run), `--uninstall [--purge]`. Re-running upgrades or
  repairs in place. See [Install](docs/install.md).
- **First-run wizard.** Through the pinned gateway 0.3.0, a bare `abstractgateway serve` binds
  `127.0.0.1`, creates the admin user and prints a one-time console link; the console's first-run
  guide sets up a local engine, a default model that fits the machine, and the apps.
- **Models and Engines in both entry points.** Through the pinned AbstractCore 2.14.0 and gateway
  0.3.0, `abstractcore serve` and `abstractgateway serve` both offer **Models** (catalog with a fit
  verdict for this machine, installed models with sizes, download, delete) and **Engines**
  (detect and install Ollama, LM Studio, MLX, llama.cpp; every install shows its command first)
  in their web consoles, their terminal consoles (`abstractcore-console`,
  `abstractgateway-console`) and on the command line (`abstractcore models|engines`,
  `abstractgateway models|engines`). `abstractcore serve` gains a web console at `/console`.
- **Engine installs** from the console or the bootstrap flags (`--with-ollama`,
  `--with-lmstudio`) use each vendor's official installer.
- `abstractframework doctor` checks the Python range (3.10–3.13), macOS 14+ on Apple Silicon for the
  `apple` profile, uv, Node.js 18+ (system or `nodejs-wheel`), free disk, and reads the gateway
  health (`ABSTRACTGATEWAY_URL`), `abstractgateway-config status --json`, Ollama and LM Studio
  reachability with read-only requests. New `--no-network` and `--timeout`; checks can report
  `info`.
- `CRATE_RELEASE_VERSIONS` lists the crates released with this version; `get_release_profile()`
  returns them under `crates`.
- Workspace scripts for source checkouts:
  - `scripts/lib/packages.txt`: one inventory of the 30 published packages (21 repositories) with
    registry names, sub-paths, dependency tiers and edges, read by every workspace script.
    `scripts/deps.sh` prints the tiers with their edges and reverse dependencies (`rdeps`) and
    validates the inventory against the package files (`check`).
  - `scripts/push.sh` (dry run by default, `--yes` to push `main`, never forced) and
    `scripts/pull.sh` (fetch + fast-forward only), grouped by tier.
  - `scripts/status.sh --registry` compares local versions with PyPI, npm and crates.io;
    `--versions` and `--tiers` add the local versions and the dependency view.
  - `scripts/build.sh` builds every package in tier order, including the Rust crates
    `abstracttui`, `abstractcore-console`, `abstractcode` and `abstractgateway-console`. New
    `--plan` and `AF_VENV_DIR`; `--python/--npm/--rust` combine; the script exits non-zero when a
    selected build fails.
  - See [Workspace scripts](docs/workspace-scripts.md).

### Changed

- The release profile pins the packages released on 2026-09-23. `pip install abstractframework`
  (and the `apple` / `gpu` extras) installs exactly these versions:

  | Registry | Package | 0.1.12 | 0.2.0 |
  |---|---|---|---|
  | PyPI | `abstractgateway` (`[apple]`, `[gpu]` in the profiles) | 0.2.30 | **0.3.0** |
  | PyPI | `abstractcore` | 2.13.42 | **2.14.0** |
  | PyPI | `AbstractRuntime` | 0.4.32 | **0.4.33** |
  | PyPI | `abstractassistant` (`[apple]` on macOS, `[gpu]` in the profiles) | 0.5.0 | 0.5.0 |
  | PyPI | `abstractagent` | 0.3.13 | 0.3.13 |
  | PyPI | `AbstractMemory` | 0.3.0 | 0.3.0 |
  | PyPI | `abstractsemantics` | 0.0.5 | 0.0.5 |
  | PyPI | `abstractvoice` | 0.11.3 | 0.11.3 |
  | PyPI | `abstractvision` | 0.3.29 | 0.3.29 |
  | PyPI | `abstractmusic` | 0.1.15 | 0.1.15 |
  | npm | `@abstractframework/flow` | 0.3.20 | 0.3.20 |
  | npm | `@abstractframework/code` | 0.4.2 | 0.4.2 |
  | npm | `@abstractframework/observer` | 0.1.12 | 0.1.12 |
  | npm | `@abstractframework/continuum` | 0.2.0 | 0.2.0 |
  | npm | `@abstractframework/entity` | 0.1.0 | 0.1.0 |
  | crates.io | `abstractgateway-console` | 0.6.0 | **0.7.0** |
  | crates.io | `abstractcore-console` | — | **0.2.0** (new) |
  | crates.io | `abstractcode` | 0.5.1 | 0.5.1 |
  | crates.io | `abstracttui` | 0.6.0 | 0.6.0 |
  | GHCR | `ghcr.io/lpalbou/abstractgateway` | 0.2.30 | **0.3.0** |
  | GHCR | `ghcr.io/lpalbou/abstractcore-server` | 2.13.42 | **2.14.0** |

  `RELEASE_VERSIONS`, `NPM_RELEASE_VERSIONS`, `CRATE_RELEASE_VERSIONS`, `abstractframework doctor`,
  the bootstrap scripts and the generated `docs/installers/install-manifest.json` follow the same
  matrix.
- `abstractgateway serve` and `abstractcore serve` bind `127.0.0.1` by default when no auth is
  configured (pinned packages). See the gateway and AbstractCore changelogs for the details.
- Install manifest schema version 2: new `bootstrap` section (gateway pin, Python version, extras
  per profile, script URLs, flags); `post_install` is console-first (`abstractgateway serve` on
  `127.0.0.1`, `/console`, claim link, service) and no longer lists `abstractcore --config`.
- `docs/installers/` describes the script bootstrap and the gateway console as the install
  experience (ADR-0038) instead of a GUI installer manager with signed per-app packages.
- Linux ARM64 installs no longer need a C compiler with the pinned gateway. Older gateway pins
  (`--pin 0.2.x`) still need `gcc` to build `psutil`; the installer warns during preflight.
- The AbstractCore server container image is documented under its published name,
  `ghcr.io/lpalbou/abstractcore-server`.

### Known limitations

- `install.ps1` is exercised in CI on Windows; the login entry created by
  `abstractgateway service install` on Windows is experimental.

## [0.1.12] - 2026-09-23

### Changed

- The release profile now pins the packages released on 2026-09-23. `pip install abstractframework`
  (and the `apple` / `gpu` extras) installs exactly these versions:

  | Registry | Package | 0.1.11 | 0.1.12 |
  |---|---|---|---|
  | PyPI | `abstractgateway` (`[apple]`, `[gpu]` in the profiles) | 0.2.28 | **0.2.30** |
  | PyPI | `abstractassistant` (`[apple]` on macOS, `[gpu]` in the profiles) | 0.4.11 | **0.5.0** |
  | PyPI | `abstractcore` | 2.13.38 | **2.13.42** |
  | PyPI | `AbstractRuntime` | 0.4.29 | **0.4.32** |
  | PyPI | `abstractagent` | 0.3.12 | **0.3.13** |
  | PyPI | `AbstractMemory` | 0.2.6 | **0.3.0** |
  | PyPI | `abstractsemantics` | 0.0.4 | **0.0.5** |
  | PyPI | `abstractvoice` | 0.10.18 | **0.11.3** |
  | PyPI | `abstractvision` | 0.3.26 | **0.3.29** |
  | PyPI | `abstractmusic` | 0.1.13 | **0.1.15** |
  | npm | `@abstractframework/flow` | 0.3.19 | **0.3.20** |
  | npm | `@abstractframework/code` | 0.3.9 | **0.4.2** |
  | npm | `@abstractframework/observer` | 0.1.11 | **0.1.12** |
  | npm | `@abstractframework/continuum` | — | **0.2.0** (new) |
  | npm | `@abstractframework/entity` | — | **0.1.0** (new) |
  | crates.io | `abstractcode` | — | **0.5.1** |
  | crates.io | `abstractgateway-console` | — | **0.6.0** |
  | crates.io | `abstracttui` | — | **0.6.0** |
  | GHCR | `ghcr.io/lpalbou/abstractgateway` | — | **0.2.30** (`0.2.30-gpu` experimental) |
  | GHCR | `ghcr.io/lpalbou/abstractcore` | — | **2.13.42** |

  `RELEASE_VERSIONS`, `NPM_RELEASE_VERSIONS`, `abstractframework doctor` and the generated
  `docs/installers/install-manifest.json` follow the same matrix. The manifest now lists the
  Continuum console and the Entity manager as npm apps, and the Apple profile states its
  macOS 14+ prerequisite.
- All three profiles resolve on Python 3.10, 3.11, 3.12 and 3.13 (Python 3.13 is now a declared
  classifier). In the `apple` and `gpu` profiles, F5-TTS voice cloning needs Python 3.11+.
- AbstractCode is a Rust terminal client (`cargo install abstractcode`, or a prebuilt binary from
  its GitHub release) plus the browser client `npx @abstractframework/code`. It is no longer a
  Python package, so the meta-package does not install it.
- Documentation describes the released framework: the release matrix, per-profile Python and OS
  requirements, the gateway's built-in web console at `/console` and the terminal console
  (`cargo install abstractgateway-console`), the npm apps, the Rust clients and the container
  images.

### Added

- Performance work shipped through the pinned packages: live prefill and generation progress for
  LLM calls (streamed through the gateway ledger and shown by AbstractCode), and a much lower
  per-turn orchestration overhead for chat workflows on the gateway, including on large run
  stores. Restart a running gateway to pick these up.
- Source-checkout tooling:
  - `scripts/af.sh` / `scripts/af-local.sh` and `scripts/start.sh` / `scripts/start-local.sh`
    start the gateway first, then the browser apps, in one terminal. A supervisor keeps the gateway
    running across app failures, restarts crashed apps within a bounded budget, and stops
    everything cleanly on Ctrl-C. `start-local.sh` builds only when you pass `--build`
    (`--build=light|apple|gpu|auto`).
  - Launchers for the Continuum console (`scripts/console[-local].sh`) and the Code Web UI
    (`scripts/code[-local].sh`).
  - `scripts/clone.sh` clones every released sibling repository, including AbstractCamera,
    AbstractContinuum, AbstractEntity, Abstract3D, AbstractUIC and AbstractTUI, into lowercase
    directories. `scripts/build.sh` builds the Rust crates (`--rust`), the new npm apps and
    AbstractCamera, and when an editable install cannot be resolved it asks `uv` to name the
    conflicting requirements.

### Fixed

- Gateway launchers wait for the previous gateway process to exit and check the runner lock before
  starting, so a restarted gateway always runs its workflows.

### Known limitations

- The `abstractcore[all]` extra cannot be resolved on any platform. The framework profiles do not
  use it; use `abstractcore[all-apple]` or `abstractcore[all-gpu]` instead.
- The full local-engine profile extras are named `all-apple` / `all-gpu` in AbstractCore,
  AbstractVoice, AbstractVision, AbstractMusic, AbstractMemory and Abstract3D, and `apple` / `gpu`
  in AbstractRuntime, AbstractAgent, AbstractGateway and AbstractAssistant. In AbstractCore,
  `apple` / `gpu` currently mean the MLX-only / vLLM-only subsets. A later release will align
  every package on `apple` / `gpu` for the full profile, keeping the old names as aliases for one
  release.

## [0.1.11] - 2026-06-14

### Changed

- Repinned the root release profile to `abstractassistant==0.4.11` after the follow-up Gateway history/message-id patch so the meta-package only points at the final published assistant build from this release wave.

## [0.1.10] - 2026-06-14

### Changed

- Synced the root Light, Apple, and GPU release profile to the published framework wave:
  `abstractgateway==0.2.28`, `abstractassistant==0.4.10`, `abstractcore==2.13.38`,
  `AbstractRuntime==0.4.29`, `abstractagent==0.3.12`, `abstractvoice==0.10.18`,
  `abstractvision==0.3.26`, `@abstractframework/flow==0.3.19`, and
  `@abstractframework/observer==0.1.11`.
- Regenerated the installer manifest and package/version guards from the root release profile so CLI doctor/manifest checks, install docs, and profile tests all match the published package set.

## [0.1.9] - 2026-06-06

### Changed

- Updated root Light, Apple, and GPU release pins to consume the permissive PDF stack:
  `abstractgateway==0.2.27`, `abstractcore==2.13.35`, `AbstractRuntime==0.4.28`,
  and `abstractvision==0.3.22`.
- The root install profiles now inherit Runtime's always-installed `pypdf` and
  `reportlab` PDF read/write path while keeping PyMuPDF-family dependencies out
  of default installs.

## [0.1.8] - 2026-06-03

### Changed

- Updated the root release profile pins and generated installer manifest to use
  `abstractgateway==0.2.26`, `abstractcore==2.13.32`, `AbstractRuntime==0.4.27`,
  `abstractagent==0.3.11`, `abstractcode==0.3.9`, `abstractassistant==0.4.9`,
  `abstractvision==0.3.19`, `abstractmusic==0.1.13`, and
  `@abstractframework/flow==0.3.18`.
- Updated Gateway/Flow install and auth docs to use Gateway user auth and the
  generated `default/admin` browser-login token instead of legacy
  `ABSTRACTGATEWAY_AUTH_TOKEN` examples for browser sign-in.
- Documented the breaking Gateway defaults cleanup for the next Gateway release:
  Gateway no longer reads `config/capability_defaults.json` overlays and uses
  only Core config files (`config/abstractcore.json`) for baseline and
  per-runtime capability defaults.

## [0.1.7] - 2026-05-31

### Added

- Added the `abstractframework` CLI with `doctor` checks for Python/package
  version consistency and `manifest` commands for installer manifest generation
  and drift checks.
- Added a generated installer manifest and schema under `docs/installers/`,
  derived from the root release pins and covering the Light, Apple, and GPU
  profiles.
- Added a public install chooser that explains Light as the remote-first full
  framework profile, with Apple and GPU as hardware-local profiles.

### Changed

- Moved installer application source out of the root framework repository into
  the standalone `AbstractInstallers` repository. The root package remains the
  release profile, documentation hub, and manifest source of truth.
- Updated local source helper scripts to use `--light` as the canonical
  remote-first profile name while keeping `--base` as a compatibility alias.

### Removed

- Removed the tracked `abstractinstallers/` prototype source tree from the root
  `AbstractFramework` repository and package source distribution.

## [0.1.6] - 2026-05-31

### Changed

- Bumped the pinned framework release set:
  `abstractcore==2.13.31`, `AbstractRuntime==0.4.26`,
  `abstractagent==0.3.10`, `abstractgateway==0.2.23`,
  `abstractflow==0.3.17`, `abstractcode==0.3.8`,
  `abstractassistant==0.4.8`, `AbstractMemory==0.2.6`,
  `abstractsemantics==0.0.4`, `abstractvoice==0.10.17`,
  `abstractvision==0.3.18`, and `abstractmusic==0.1.12`.
- Propagated the MLX-Gen `0.18.8` vision runtime floor through AbstractVision and AbstractCore so Apple Silicon installs can use the latest Wan 2.2 video runtime support.
- Included the Gateway multi-user/session control-plane release boundary, including per-user runtimes, admin user management, provider endpoint profiles, and cross-app hosted Gateway URL/session guards.

## [0.1.5] - 2026-05-29

### Changed

- Refactored the meta-package install profiles to only support:
  `pip install abstractframework` (remote-first),
  `pip install "abstractframework[apple]"`, and
  `pip install "abstractframework[gpu]"`.
  Removed legacy profiles like `all`, `backend`, `all-apple`, and `all-gpu`.
- Aligned the meta-package pins with the current repo package versions and their
  revised profile wiring (Gateway-first stack + Flow + CLI app).
- Bumped the pinned framework release set:
  `abstractcore==2.13.30`, `AbstractRuntime==0.4.25`,
  `abstractagent==0.3.9`, `abstractgateway==0.2.21`,
  `abstractflow==0.3.16`, `abstractcode==0.3.7`,
  `abstractassistant==0.4.7`, `AbstractMemory==0.2.6`,
  `abstractsemantics==0.0.4`, `abstractvoice==0.10.17`,
  `abstractvision==0.3.17`, and `abstractmusic==0.1.12`.
- Installed the full Python ecosystem by default (including `abstractassistant`), and
  upgraded it to hardware-local profiles via `abstractframework[apple]` / `[gpu]`.
- Updated the macOS installer manifest to install `abstractframework[apple]` for the full framework.

### Documentation

- Revised the core documentation set for a clearer “two entry points” mental model (AbstractCore SDK vs AbstractGateway control plane), plus a more practical onboarding flow for authoring/deploying `.flow` bundles and monitoring/scheduling runs with AbstractObserver.
- Removed stale install instructions suggesting `abstractgateway[http]` (and `abstractgateway[http,telegram]`) are required for HTTP/SSE or Telegram bridge support; the base `abstractgateway` install already includes the server stack and these extras are compatibility aliases.

## [0.1.4] - 2026-05-26

### Changed

- Bumped the pinned framework release set:
  `abstractcore==2.13.25`, `abstractruntime==0.4.21`,
  `abstractagent==0.3.7`, `abstractflow==0.3.13`,
  `abstractgateway==0.2.17`, `abstractmemory==0.2.6`,
  `abstractsemantics==0.0.4`, `abstractvoice==0.10.16`,
  `abstractvision==0.3.12`, `abstractmusic==0.1.11`, and
  `abstractassistant==0.4.5`.
- Updated the global install profile wiring (core default extras, Gateway/Memory
  extras, and Apple/GPU aggregate profiles) to match the current gateway-first
  release set.
- Tightened repo hygiene so local-only artefacts and sibling projects (venvs,
  caches, and independent repos like SmartNote / AI-Space) stay out of
  AbstractFramework version control and distribution sources.
- Scoped pytest discovery to the root `tests/` folder to avoid collecting tests
  from sibling checkouts that are present locally for orchestration.

### Added

- Added installer documentation and scaffolding under `abstractinstallers/`,
  including:
  - A macOS Tauri v2 installer-manager prototype (`abstractframework-macos`)
  - An AbstractCore installer script + GUI prototype (`abstractcore`)
  - A Tauri init template for future installers (`tauri-init-template`)
- Added helper scripts for orchestration and local dev:
  `scripts/commit.sh`, `scripts/gateway-flow.sh`, and `scripts/gateway-flow-local.sh`.
- Added a root-level install-profile pin alignment test:
  `tests/test_install_profiles.py`.
- Expanded ecosystem docs (ADRs, guides, scenarios, installers pages, and
  backlog entries) to reflect current gateway-first deployment patterns.

### Removed

- Removed an internal memory summary artefact that should not have been tracked.

## [0.1.3] - 2026-05-08

### Changed

- Bumped the pinned framework release set for the install-profile alignment:
  `abstractcore==2.13.12`, `abstractruntime==0.4.8`,
  `abstractagent==0.3.2`, `abstractgateway==0.2.4`,
  `abstractmemory==0.2.4`, `abstractsemantics==0.0.3`,
  `abstractvoice==0.9.2`, `abstractvision==0.3.3`, and
  `abstractmusic==0.1.1`.
- Added native hardware aggregate extras:
  `abstractframework[apple]`, `abstractframework[gpu]`,
  `abstractframework[all-apple]`, and `abstractframework[all-gpu]`.
  The `apple` and `gpu` root profiles delegate to the matching full Gateway
  deployment profile; the `all-*` profiles pin the whole ecosystem.
- Documented the Python-vs-Docker split: Python installs can use native Apple
  and GPU profiles, while Docker remains the lightweight Gateway server image
  plus the explicit NVIDIA server image.

## [0.1.2] - 2026-02-12

### Changed

- **Bumped `abstractcore` pin from `2.11.8` to `2.11.9`**
- **Fixed `abstractgateway` pin from `0.2.1` to `0.1.0`** (aligned with actual repo version)
- **Bumped framework version from `0.1.1` to `0.1.2`**

### Documentation

- **Comprehensive documentation overhaul** surfacing 21 previously hidden capabilities:
  - Added "What Can You Build?" section to README with 12 concrete use cases
  - Added "Key Capabilities in Depth" section with code examples (MCP, structured output, streaming, voice, vision, glyph compression, embeddings, server, scheduling, event bridges, CLI apps, evidence/provenance)
  - Enhanced docs/README.md as a welcoming hub with "What's Possible" capability overview
  - Updated docs/architecture.md with MCP integration, evidence/provenance, scheduled workflows, split API/runner, and media pipeline architectures
  - Added 3 new getting-started paths: MCP Integration (Path 13), Structured Output (Path 14), OpenAI-Compatible Server (Path 15)
  - Added 17 new FAQ entries covering MCP, structured output, streaming, async, glyph compression, embeddings, server mode, CLI apps, snapshots, interaction tracing, voice cloning, GGUF models, scheduled workflows, event bridges, split API/runner, SQLite backend
  - Enhanced docs/api.md with "Where to Find Specific APIs" navigation table
  - Updated docs/glossary.md with 9 new terms (Snapshot, History bundle, Provenance, Evidence, MCP, Event bridge, Structured output, Glyph compression, Interaction trace)
  - Updated llms.txt with full ecosystem repo list and enriched descriptions

## [0.1.1] - 2026-02-04

### Added

- **Unified release profile API metadata** in `abstractframework/__init__.py`:
  - `RELEASE_VERSIONS` (pinned package versions for global profile)
  - `CORE_DEFAULT_EXTRAS` (default AbstractCore extras installed by this release)
  - `get_release_profile()` helper

### Changed

- **Global `abstractframework==0.1.1` profile is now full-stack by default**:
  - Pins and installs all ecosystem Python packages together:
    - `abstractcore==2.11.8`
    - `abstractruntime==0.4.2`
    - `abstractagent==0.3.1`
    - `abstractflow==0.3.7`
    - `abstractcode==0.3.6`
    - `abstractgateway==0.2.1`
    - `abstractmemory==0.0.2`
    - `abstractsemantics==0.0.2`
    - `abstractvoice==0.6.3`
    - `abstractvision==0.2.1`
    - `abstractassistant==0.4.2`
  - Installs `abstractcore` with `openai,anthropic,huggingface,embeddings,tokens,tools,media,compression,server`
  - Installs `abstractflow` with `editor`
- **Docs repositioned to a single-entrypoint experience**:
  - `README.md` now leads with one-command install and pinned version table
  - `docs/README.md`, `docs/getting-started.md`, and `docs/faq.md` now describe the full-release install path first
  - Added a dedicated "create more solutions" section in `README.md` for `.flow`-based specialized agent deployment
- Updated `scripts/install.sh` to install `abstractframework==0.1.1` directly
- Updated status output in `abstractframework.print_status()` to point to one-command full install

### Technical (not user-facing)

- Switched `pyproject.toml` dependency strategy from open-ended/minimal constraints to pinned ecosystem versions for deterministic global installs

## [0.1.1] - 2026-02-04

### Added

- Initial release of AbstractFramework as an **Agentic OS** — an open-source operating system for AI agents
- Positioned as a complete, end-to-end infrastructure with no black boxes and no external dependencies
- Comprehensive documentation:
  - `README.md` - Main entry point and overview
  - `docs/getting-started.md` - Installation and setup guide
  - `docs/architecture.md` - System design and components
  - `docs/configuration.md` - Environment variables reference
  - `docs/faq.md` - Frequently asked questions
- Installation script (`scripts/install.sh`)
- Meta-package with optional dependencies:
  - `abstractframework[all]` - Full installation
  - `abstractframework[backend]` - Backend services only
  - Individual component extras

### Components

Python packages (PyPI):
- abstractcore - LLM abstraction layer
- abstractruntime - Durable execution engine
- abstractagent - Agent framework
- abstractflow - Workflow orchestration
- abstractcode - AI coding assistant backend
- abstractgateway - HTTP API gateway
- abstractmemory - Temporal triple store (KG substrate)
- abstractsemantics - Semantics registry + KG assertion schema helpers
- abstractvoice - Speech-to-text & TTS
- abstractvision - Image & video processing
- abstractassistant - High-level assistant API

JavaScript packages (npm):
- abstractobserver - Gateway-only observability UI (Web/PWA)
- @abstractframework/ui-kit - Shared UI components
- @abstractframework/panel-chat - Chat panel components
- @abstractframework/monitor-flow - Flow monitoring components
- @abstractframework/monitor-gpu - GPU monitoring widget
- @abstractframework/monitor-active-memory - Memory explorer components
