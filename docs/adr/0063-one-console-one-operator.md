# ADR 0063: One Console Multi-Homed, One Operator Attested Once

Status: Accepted — operator implementation GO 2027-01-01 ("ok, ultracode to ensure the
plan and strategy is as clean, simple, robust and efficient as possible, then continue
with the developments. i am expecting the full abstractions to be implemented and fully
functional, observable...").
Date: 2027-01-01
Source: SEC-ABS rounds 2–4 (laws 11, 13); continuum + hub + gateway memos

## Context

Multiple cities threaten two quiet fragmentations: a proliferation of
consoles (or a new "meta-console" app that secretly becomes the superhub),
and a fragmented operator identity whose ownership, colleague-notes and debt
graph stop composing across cities.

## Decision

1. ONE CONSOLE, MULTI-HOMED — MARK, NEVER MERGE. The single pane of glass is
   the EXISTING console holding one session per city (the machine directory
   as its root). Never a new meta-console app. No view silently joins across
   scopes; cross-scope pages carry provenance per lane; cross-city ordering
   is eventually-consistent by design — shown, not faked. The audit view
   shows flagged rows greyed; the default view filters them (draft 0060).
2. ONE OPERATOR, ATTESTED ONCE. The operator is ONE principal: a keypair
   registered in the machine directory and honored by every city's doors and
   hall as the grant-minting root. The SSH model — one rule, not an identity
   platform. Sign-in remains per city (one keypair, N doors); the keypair is
   what makes N doors one owner. ROTATION IS SELF-CERTIFYING: a key rotation
   is a record SIGNED by the CURRENT operator key; each city's doors pin the
   current key and accept only a validly-signed successor (SSH-style key
   continuity). A bare directory edit changes nothing and is refused loudly
   — the directory never becomes authority.

## Consequences

- The honest multi-city cost is N sign-ins, not N consoles and not N
  identities.
- The directory stays transport-plus-attestation-registry; it still grants
  nothing (draft 0058) — a city's doors decide what the attested operator
  may do there, they merely agree on WHO the operator is.

## Enforcement

- Reviews refuse: a standalone cross-city console app; any view that merges
  cross-scope rows without per-lane provenance; any second operator-identity
  mechanism (no PKI, no accounts federation).
- Colleague-notes and the debt graph key on the attested principal, never on
  per-city account ids.

## Validation

- A provenance vector: a two-city page must render each lane's origin city;
  strip the mark and the check goes red.
- An attestation vector, proving the defense not the attack: an unsigned key
  replacement in the directory is ignored and raises loudly; a rotation
  signed by the current key propagates, and the old key is refused after it.
