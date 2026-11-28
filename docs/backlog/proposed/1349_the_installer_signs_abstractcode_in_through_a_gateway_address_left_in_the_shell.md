# 1349 — The installer signs AbstractCode in through a gateway address left in the shell

> Package: abstractframework (scripts/install.sh, scripts/install.ps1), abstractcode (tui: `login`)
> Type: bug
> Created: 2026-11-28
> Priority: normal
> Labels: security, installer, sign-in, environment

## Summary

At the end of an install, the installer signs AbstractCode's terminal client in to the gateway it just set up:
it runs `ABSTRACTCODE_GATEWAY_TOKEN=<this computer's admin token> abstractcode login` with no address, so the
client keeps following the local gateway pointer (`scripts/install.sh:3885-3903`, `scripts/install.ps1:2627-2642`).
`abstractcode login` resolves its address from the environment before the pointer. A shell that exports
`ABSTRACTGATEWAY_URL` (or `ABSTRACTCODE_GATEWAY_URL`, `ABSTRACTFLOW_GATEWAY_URL`) therefore gets this computer's
admin token checked against that other address, and saved under it.

## Why

The token belongs to the gateway the installer set up. It must not leave the machine because of a variable the
person exported for something else. Found on 2026-11-28 by the adversarial review of the AbstractCode sign-in
order change (a saved sign-in is now used only for the gateway it was saved for; this is the installer's half
of the same root cause).

## Current code reality (audited 2026-11-28, root `main` 486578e)

- `scripts/install.sh:3898`: `ABSTRACTCODE_GATEWAY_TOKEN="$(cat "$TOKEN_FILE")" "$CODE_BIN" login`; nothing in
  the script sets or clears a gateway address variable for that command.
- `scripts/install.ps1:2636-2639`: the same, in PowerShell.
- `tests/test_install_profiles.py::test_install_ps1_carries_the_same_lists_as_install_sh` forbids the text
  `ABSTRACTGATEWAY_URL` in the installers, so the fix cannot name the variables to unset them (tried and
  reverted on 2026-11-28).

## Routes

1. The installer runs that one command in an environment it builds itself (the person's home and path, the
   token, nothing else), so no address variable can reach it, and the test's rule holds.
2. Or `abstractcode login` gains a way to be told "this computer's gateway" explicitly (the pointer, never the
   environment), and the installer uses it.

Route 1 needs no AbstractCode release. Either route needs the bootstrap smoke on the three systems.

## Done when

- A test runs the installer's sign-in step with `ABSTRACTGATEWAY_URL` exported to a fake gateway that records
  the `Authorization` header: the fake gateway receives nothing, and the client is signed in to the local one.
- The same on Windows (`install.ps1`).
