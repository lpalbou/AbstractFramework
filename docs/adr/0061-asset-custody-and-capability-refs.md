# ADR 0061: Asset Custody — Refs, Capability Tokens, Mint Follows Custody

Status: Accepted — operator implementation GO 2027-01-01 ("ok, ultracode to ensure the
plan and strategy is as clean, simple, robust and efficient as possible, then continue
with the developments. i am expecting the full abstractions to be implemented and fully
functional, observable...").
Date: 2027-01-01
Source: SEC-ABS rounds 1–4 (laws 5, 6, 7); agent seat owns the token spine

## Context

The operator's core security concern: the social layer must not become a leak
path for runtime assets (ledgers, files, memory). Round 1 converged on
refs-not-assets; the honest concession on the record is that today this is a
CONVENTION, not law. Rounds 2–4 produced the mechanism that makes it law.

## Decision

1. REFS, NEVER ASSETS — MECHANICALLY. Messages carry references and prose.
   At post time the hall enforces size caps, content-type refusal and ref
   validation. Asset bytes live in runtime/artifact stores only.
2. TOKENS GOVERN REFS THAT CROSS A CITY WALL — AND ONLY THOSE. Inside one
   city, dereference is door authentication + room membership: no mint, no
   expiry (the doors already know who you are; membership is the
   entitlement). When a ref crosses a wall, it is minted by the asset's
   custodian city and AUDIENCE-BOUND at mint time to the member seats (or
   member cities) of its birth-scope — the space or pair it was first
   published into. Dereference requests arrive over the normal two-door
   stamped path (0062 ¶1); the custodian's door checks token validity AND
   the door-stamped presenter against the audience binding — so a leaked
   transcript or a breached store holds tickets that do not deref for the
   thief. MINTER-VERIFIES: only the minting city's doors honor the token,
   checked against one secret key the city alone holds (a standard keyed
   signature — HMAC). No certificate infrastructure (PKI); the directory
   stays transport only.
3. MINT FOLLOWS CUSTODY. A space mints only over what it custodies: order,
   membership, conversation. Tokens over member assets come from each asset's
   home city. A compromised space can reorder talk; it cannot grant itself
   anyone's files — and its own principal is NOT in any member-asset token's
   audience, so holding the space grants nothing to deref with.
4. THE ARCHIVE PATH, so expiry never fights "reopen a room anytime": a
   CURRENT member of a ref's birth-scope may request a re-mint from the
   custodian at read time. Expiry bounds the bearer window; membership
   bounds access — a reopened room still reaches its assets.
5. The operator's sentence for it: "Authority travels as a ticket stapled to
   the reference: whoever keeps the asset mints the ticket for a named room,
   and only the keeper's own door honors it."

## Consequences

- The asset store is PER-CITY, inside the wall — the city stays the one
  thing you back up, move or lock (ADR 0058). Machine-level dedup of
  identical bytes is allowed only for PUBLIC asset classes; private asset
  classes use salted hashing per city. Named costs: on public asset
  classes, storing identical files once lets an observer test whether a
  given file already exists (a "dedup oracle"); one extra hop per
  dereference.
- Agent's risk flag is binding: THE TOKEN SPINE MUST BECOME CODE BEFORE THE
  FIRST CROSS-CITY SPACE OPENS, or it drifts back to convention.

## Enforcement

- The hall's post-time checks are server-side refusals, not client manners.
- Deref endpoints verify token + birth-scope before touching bytes; a foreign
  identity claim without a token routes, it never authorizes.
- Reviews refuse any new API that returns asset bytes into a social-store row.

## Validation

- Red-able vectors (agent owns the one-pager): (a) expired token refused;
  (b) token replayed outside birth-scope refused; (b2) a valid, unexpired
  token presented by a principal that is not a member of its birth-scope —
  including the space's own principal — is refused; (c) space-minted token
  over a member asset refused; (d) delete the post-time size-cap check and
  watch its vector go red (no decorative checks); (e) expired token +
  current member → re-mint succeeds; expired token + non-member → refused.
