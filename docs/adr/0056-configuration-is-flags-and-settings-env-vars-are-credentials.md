# ADR 0056: Configuration Is Flags and Settings Pages; Environment Variables Are for Credentials Only

Status: Accepted — operator ruling, stated repeatedly and most recently 2026-12-30 ("all
parameters should be --parameter and customizable in the environment itself. env variables are
for credentials"; earlier, 2026-12-26: "I HATE env variables ... only use --parameter and keep
env variables for credentials").

## Context

Tuning knobs keep appearing as environment variables. The most recent case: the gateway's
request-concurrency limit — the setting at the center of a production incident where every
client on the machine got `429 Too Many Requests` — is adjustable only through
`ABSTRACTGATEWAY_MAX_CONCURRENCY` (with `ABSTRACTGATEWAY_MAX_BODY_BYTES`, `..._MAX_SSE`,
`..._LOCKOUT_AFTER`, `..._TRUST_PROXY` and friends beside it in
`abstractgateway/src/abstractgateway/security/gateway_security.py`). An operator debugging that
incident cannot discover the knob from `--help`, cannot see its current value in the console,
and cannot change it without restarting the process with a mutated environment.

Environment variables are the wrong surface for configuration because they are invisible
(nothing lists which ones a process honors or what it read at boot), unvalidated (a typo in the
name silently falls back to the default), per-process rather than per-deployment (two shells
disagree), and undocumented by construction (no `--help`, no settings page). They are the right
surface for exactly one thing: credentials — API keys, bearer tokens, passwords — because those
must stay out of files, command lines and process listings.

Older ADRs (0026, 0027) casually name "env var / config key" as configuration sources; they
predate this ruling.

## Decision

For every package in this workspace:

1. **Every tunable is an explicit parameter.** A configuration value — a limit, a timeout, a
   TTL, a path, a port, a mode switch, a feature toggle — is set by a command-line flag
   (`--max-concurrency 256`) with a documented default, by the application's settings file, or
   by its own settings page where one exists (the gateway console's settings pages count). New
   `NAME_*` environment knobs are not added, in code or in designs and proposals.
2. **Environment variables carry credentials only.** API keys, tokens, passwords. Nothing else.
   Out of scope: reading the operating system's own variables (`PATH`, `HOME`, `TMPDIR`, proxy
   settings) and honoring a third party's documented variables (`OPENAI_API_KEY`,
   `ANTHROPIC_API_KEY` — credentials anyway) stays allowed. This ADR governs the knobs we
   invent, not the platform's.
   Also out of scope (operator ruling, 2026-12-30): a per-invocation developer test toggle with
   no persistent value (`UPDATE_GOLDENS=1 cargo test`-style), where the test runner accepts no
   custom flags — it configures one developer test run, never the shipped product. A
   settings-like test gate (a path, a URL, a binary pick) is NOT exempt: test harnesses and
   scripts otherwise follow this ADR (operator ruling, 2026-11-01), via a flag, a committed
   config value, or an xtask-style runner.
3. **A server's runtime-adjustable settings live in its settings surface.** When the
   application has a console or settings page, the tunable is editable there too, and the live
   value is readable there.
4. **Existing env knobs are debt, not precedent.** Each package migrates its `NAME_*` config
   knobs to flags/settings on its next touch of the file that reads them; the env spelling may
   be kept temporarily as a deprecated alias that warns on use, never as the only spelling.
5. Where ADRs 0026/0027 say "env var / config key" as a configured source, read "flag / config
   key": this ADR governs new work.

## Consequences

- `--help` and the settings pages become the complete inventory of what is tunable; incident
  debugging starts from a discoverable surface.
- Boot code grows flag definitions it previously got "for free" from `os.environ` reads.
- Credentials remain in the environment, so secret-handling guidance does not change.
- Migration is incremental: a package only pays when it next touches the reading code.

## Enforcement

- Code review refuses new `os.environ` / `std::env` / `process.env` reads whose name is not a
  credential, and refuses proposals that describe a tunable as an environment variable.
- `grep -rn "getenv\|os.environ\|std::env::var\|process.env"` over a package, minus credential
  names and the out-of-scope reads named above (platform variables, per-invocation test
  toggles), is the audit; anything left is listed as debt in that package's backlog.
- Release audits (the per-seat release reports) flag remaining env knobs in the packages they
  cover.

## Validation

- A package is compliant when its `--help` (or settings page) names every tunable the process
  reads, and the grep above returns only credential reads and deprecated-alias warnings.
- First concrete target: `abstractgateway`'s `ABSTRACTGATEWAY_MAX_CONCURRENCY` and siblings
  become `abstractgateway serve` flags plus console Network/Settings entries, surfaced with the
  concurrency-limiter fix that the 2026-12-30 429 incident forced.

## Affected Packages

All. First movers: abstractgateway (incident-adjacent knobs), then any package whose next
release audit lists env-knob debt.

## Related

- ADR 0026, ADR 0027 (older wording superseded on this point by §5 above)
- ADR 0033 (config entrypoints and server boundaries — the settings surfaces this ADR points at)
- The 2026-12-30 gateway 429 incident (concurrency limiter exhaustion; see the gateway seat's
  fix work)
