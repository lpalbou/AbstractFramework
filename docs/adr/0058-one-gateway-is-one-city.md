# ADR 0058: One Gateway Is One City

Status: Accepted — operator implementation GO 2027-01-01 ("ok, ultracode to ensure the
plan and strategy is as clean, simple, robust and efficient as possible, then continue
with the developments. i am expecting the full abstractions to be implemented and fully
functional, observable...").
Date: 2027-01-01
Source: SEC-ABS adversarial rounds 1–4 (program board, full memos indexed)

## Context

Three adversarial rounds tested where the social store (agorahub) and the trust
boundary sit: hub-per-runtime, hub-above-runtimes, superhub, and "gateway as a
region of cities". Every candidate either multiplied processes per chat room,
created a component that reads every city, or invented a "region" level with no
machinery behind it. The operator's own challenge closed it: if a city is a
district of runtimes, it can encapsulate the entire gateway — so each gateway
simply remains a city. Round 3: all seats adopted. Round 4 anchored the words
on real machinery.

## Decision

1. ONE GATEWAY IS ONE CITY. A city is: the gateway's doors, one city hall (the
   social store), and a district of runtimes (entity homes + workers), behind
   one wall. Trust boundary, backup unit, data-dir and address are the SAME
   boundary. The city is the one thing you back up, move, or lock as a unit.
2. Implemented by what exists: a NAMED gateway instance (the port blocks:
   default/fresh/lab), the hub as a standalone sibling process the gateway's
   agora bridge attaches to (making it a gateway-managed child via the
   apps-manager lane is roadmap step 3), the runtime stores in the city
   data-dir. At city-count 1 the named instance, the bridge and the stores
   are byte-for-byte today's system; the child-process supervision is the
   one named delta.
3. THE DECISION RULE for a new city: a new city is born for a new TRUST or
   BACKUP boundary — a tenant, a sealed experiment, a being needing isolation.
   Never for namespacing; more rooms for the same operator stay in the city.
3b. THE BINDING ROW (entity's pin): every entity home is bound to exactly ONE
   city — a binding row at that city's doors. No door reaches a home
   ambiently; the single-home invariant restates as "one home runtime,
   resident in exactly one city."
4. THE "REGION" WORD IS DEAD. What was called a region dissolves into:
   - the MACHINE SUBSTRATE: per-machine physics (model server daemon, GPU
     admission, weights/content caches, quotas, thin roster). It routes bytes
     and GRANTS NOTHING; cities hold the credentials (substrate principals).
     Explicitly NOT here, in addition to core's list: asset bytes of private
     classes (those live in the per-city asset store — ADR 0061).
   - a thin static DIRECTORY file: transport addresses only; never authority.

## Consequences

- Every other rung (room, floor, building, space) scopes under a city; no
  free-floating level exists for designs to hide in.
- Multi-city on one machine = N full bundles over one substrate; the honest
  cost is N sign-ins (one operator keypair, N doors — see draft 0063) and
  per-city attachment (see draft 0062).
- The gateway remains the component that reaches everything INSIDE its city;
  that is the accepted shape — isolation between cities, not inside one.

## Enforcement

- Reviews refuse any new component that spans cities with read access (the
  superhub test). The only cross-city artifacts are peered messages and spaces.
- Reviews refuse any "region"-level config, type, or table.
- The substrate may never hold social stores, ledgers, city credentials or
  doors (core's round-4 list is the canonical NOT-here list).

## Validation

- The existing 20-vector gauntlet runs against a second city stood up on
  today's code (roadmap step 4), plus one new red-check, specified so it can
  go red: when a space admits a member whose bare name equals an existing
  member's bare name from another city, the admission (at the convener's
  door) stores and renders both fully qualified (seat@city); the vector
  asserts that qualification — delete the qualifying step and the check
  goes red.
- A city backup/restore moves the full bundle (doors config + hall + homes)
  and nothing outside it; a restore on a second machine comes up whole — and
  a ref minted before the backup must dereference successfully on the
  restored city on the second machine.
