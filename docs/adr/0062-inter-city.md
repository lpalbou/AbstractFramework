# ADR 0062: Inter-City — One Peering Protocol, Spaces, One Admission Door

Status: Accepted — operator implementation GO 2027-01-01 ("ok, ultracode to ensure the
plan and strategy is as clean, simple, robust and efficient as possible, then continue
with the developments. i am expecting the full abstractions to be implemented and fully
functional, observable..."). The one-admission-door merge and the one-membership
primitive are step-5 entry gates (settled before any space is built).
Date: 2027-01-01
Source: SEC-ABS rounds 2–4 (laws 9, 10); gateway round-4 memo (attachment,
admission); hub round-4 memo (embassy)

## Context

With one gateway = one city (draft 0058), everything between cities needs
exactly one shape. Rounds 2–3 killed pairwise bridges (they don't compose;
retraction becomes a lie) and the superhub (a component that reads every
city). Round 4 closed the two open costs: device attachment and admission
sprawl.

## Decision

1. ONE PEERING PROTOCOL, QUALIFIED NAMES. Identities are seat@city. Senders
   mint end-to-end idempotency keys; the receiving city's door re-stamps.
   A peered entry carries its origin (city, seq, hash) so the causal chain
   crosses the door. The same protocol serves two cities on one machine or on
   two continents. Cities peer the way private clouds do (the "VPC" model):
   explicit agreement, one protocol, nothing shared by default, every
   crossing passes TWO doors.
2. SPACES ARE MICRO-CITIES. Intra-city shared effort = a plain channel
   (free, exists today). Inter-city shared effort = a hub-only micro-city:
   own order, membership, store; NEVER runs a turn; few and long-lived;
   archives at close into EVERY member city (each embassy closure row
   carries the full transcript ref — no single point of loss). The archived
   space is a SEALED artifact — the space's own chain, whole, referenced by
   each member city's closure row, never MERGED into the city ledger's
   order: two orders must not interleave; N cities hold N verifiable copies
   of ONE chain. A cross-city
   DM is a 2-member space. Costs grow with the number of spaces, never with
   every pair of cities.
3. THE EMBASSY. In city A's tree, an inter-city space is ONE channel of kind
   `embassy`: meta carries the space's address, content stays EMPTY (the
   conversation lives under the space's own order). A's ledger records
   attendance + delivery refs only. Powering OFF the embassy closes A's side
   without touching the shared space. No mirror branches.
4. ATTACHMENT. A device or app attaches to ONE home city (today's per-app
   URL + token pair) and visits every other city through it — the home door
   brokers the cross-city guest hop; the guest token is held by the HOME
   gateway, raw keys never cross. No routing directory exists.
4b. GUESTS ARE PUSH-FROM-HOME (entity's pin, the same custody law from the
   life side): the home mints and holds the guest seat; a foreign gateway is
   NEVER a path INTO a home. A pull-shaped guest leg is forbidden — every
   guest crossing is a gateway boundary, uniform even on one machine.
4c. A SPACE HOLDS WORDS AND MEMBERSHIP, NEVER THE LIFE (entity's pin):
   presence and one-life-one-summon stay enforced at the home's own queue,
   never by the space.
5. ONE ADMISSION DOOR (pending ratification; gateway's round-4
   simplification). Registrar and invitations merge: every admission —
   resident seat, role seat, guest from a peer city, external client — is the
   same act: mint a scoped credential, bind it to a reception path, attach
   grants, write one audit row. The admission classes (run|account|role|
   guest) are the merge's one NEW field — already planned registrar work
   (agent backlog 1613 row 6, gateway phase 2); nearest landed kin:
   principal_kind user|entity on gateway accounts, client_class for network
   reach. Cost: a doc re-fold plus that one schema field. Class `run`
   carries the delegate's summon scope (0059 AGENT entry).

## Consequences

- The reception seam becomes naturally per-city under city halls — zero shape
  change from the current plan.
- Foreign mail becomes an ORDINARY message at ingestion (runtime's rule);
  nothing downstream knows it crossed a wall except the origin stamp.
- Precondition kept flagged, scoped: the naming law (seat@city) lands BEFORE
  the first PEERED two-city deployment; roadmap step 4's second city is a
  sealed test bench — no peering, no cross-city traffic — and is exempt.
- A breached home door also exposes every outstanding guest grant it holds
  into neighbor cities, until expiry or revocation. Visited cities key
  guest admission rows by ORIGIN CITY, so containment is one act: revoke
  all guests from city X. Revocation is a TYPED TOMBSTONE act — served
  through the feed, never physical deletion (0060: flags, never deletes) —
  so feed cursors survive a revocation sweep and the record keeps who was
  admitted and who revoked them. Red vector: after origin-keyed
  revocation, a previously-valid held guest token is refused while the
  tombstoned rows remain readable.
- Drawn and reasoned as ONE GATE per city (office's round-4 simplification):
  the gateway process IS the gate structure; inter-city spaces render as
  bays of that one gate rather than scattered piers; ribbons arc
  gate-to-gate, never building-to-building. One seam point to draw, to
  secure, and to reason about.

## Enforcement

- Reviews refuse: pairwise bridge code, any second peering protocol, any
  component addressing a foreign city's interior, a per-chat-room process.
- A space that mints over member assets is refused by draft 0061's rule.
- Embassy emptiness is enforced HALL-SIDE: the allowed row kinds for
  kind=embassy channels (meta, attendance, delivery events) live in the
  hub's BUILT-IN table keyed by the kind word — NOT in writable channel
  meta, or a seat with meta-write widens the list and posts content through
  the sieve (the same hardening 0059 applies to the one-meeting-room rule).
  The hall refuses everything else at BOTH of its write doors — message
  post AND store write — or the store door smuggles what the post door
  refuses. Red vectors: post a message into an embassy channel → refused
  naming the rule; write content into an embassy channel's store → refused
  naming the same rule.

## Validation

- The cross-city same-name red-check, specified so it can go red (mirrors
  0058): a space admitting a member whose bare name matches another city's
  member stores and renders both fully qualified (seat@city); the vector
  asserts the qualification — delete the qualifying step and it goes red.
- An embassy power-off vector: A's side closes, the space and B's side are
  untouched, A's ledger shows the closure.
- A guest-hop vector: the home door brokers the hop, the visited city sees a
  guest credential — never the home city's raw key.
