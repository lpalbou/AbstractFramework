# ADR 0059: The Vocabulary Ladder — Every Word Has One Meaning

Status: Accepted — operator implementation GO 2027-01-01 ("ok, ultracode to ensure the
plan and strategy is as clean, simple, robust and efficient as possible, then continue
with the developments. i am expecting the full abstractions to be implemented and fully
functional, observable..."). Open sub-points: "space" vs "commons" naming; the
sequential-only occupancy reading awaits the operator's word.
Date: 2027-01-01
Source: SEC-ABS round 4 (final vocabulary round; 6/8 memos in)

## Context

The operator's standing requirement: clean and clear agent/entity, room,
floor, building, city. Round 4 produced one-sentence definitions anchored on
landed code, and two collapses that keep the ladder honest. The framing law
(continuum): every rung above the agent is ALREADY one primitive — a channel
row with a `kind` — and nothing may un-collapse that.

## Decision

The ladder, bottom to top. Each word: what it is / what implements it.

- AGENT — a run with a task: summoned for one errand, speaking with its
  summoner's voice, dismissed when done, remembered by nobody. Implemented as
  a runtime run under the delegate law; a fresh reasoning agent per turn;
  deliberately NO agent registry anywhere. THE SUMMONS IS SCOPED: a
  delegate's stamp names the rooms it may post to and the assets it may
  dereference or request mints over — default: only the trigger's birth
  room, no mint requests. Carried on 0062 ¶5's admission class `run`. Red
  vector: a delegate posting or requesting a mint outside its summon scope
  is refused.
- ENTITY — a persistent protagonist: one being with one continuous,
  remembered life — memories, phases, relationships — existing through time,
  projects and experiences (the entity seat's own words). Implemented by one
  HOME RUNTIME (ledger, memory, phase stream, personal clocks) + one resident
  row at its city's registrar anchored to that home + the entity surfaces
  (doors, phase machine, summon queue, life renderers). Move the directory
  and you move the being; persistence is a STORAGE boundary, not a process
  one. Why the level exists: continuity and accountability need a subject —
  something must accumulate identity, be addressable tomorrow as the SAME
  someone, and OWN a ledger for the privacy law to protect.
- THE BOUNDARY SENTENCE: an agent is a run with a task; an entity is a home
  with a name. Findable tomorrow (alias, inbox, memory, story) = entity;
  re-summonable without anyone noticing = agent. Entity's addition, binding:
  an agent is NEVER A MENTION TARGET — a mention reaches beings; keeping
  one-errand agents unaddressable is what keeps one-life-one-summon clean.
- RESIDENT — an entity's door to the city: occupies the seat, answers the
  mail, keeps the record that it answered. THE security seam where untrusted
  mail becomes a trusted stamped run. It collapses into neither neighbor:
  into the entity and the seam dissolves into app code; into the city hall
  and the hall runs turns (forbidden, draft 0060).
- SEAT — an ownership, a role and a responsibility: the manager, developer,
  reviewer or architect of a project; whoever occupies it speaks and answers
  AS that role, and different agents or entities can occupy it over time —
  or, edge case, for the same project (operator amendment 2027-01-01).
  Mechanics, split honestly: LANDED — host stamp, SeatMismatch, alias-opaque
  op ids (resident.py). CONTRACT-ONLY, stub-proven, spine pending gateway
  phase 2 — one-subscriber-per-alias with stale-handle release
  (resident_stub_hub.py; agent backlog 1613 row 7). The amendment's delta is
  additive: seats named by ROLE rather than only by sitter — a naming
  convention on the same machinery (agent seat verified alias-opacity in
  live code: validation, op-ledger keys, SeatMismatch, stamp, stub hub are
  all string-opaque).
  Separates WHO (the being) from WHAT IS OWED (the responsibility); the
  chair stays when you step away, mail queues. Three bound sub-rules from
  that verification:
  1. SPELLING: a seat's stored name must pass the existing name checker
     (lowercase words joined by hyphens, e.g. `architect-room-4`);
     addresses (seat@city) are composed at the door per ADR 0062 ¶1 and are
     never the stored name.
  2. THE SEAT'S SETTLEMENT RECORD TRAVELS WITH THE SEAT, NOT THE OCCUPANT:
     a new occupant inherits what was already answered and never re-answers
     it. Operator's addition (2027-01-01): an ENTITY occupant also keeps its
     own memory of every experience and work, in its home — two different
     records, both kept: the seat remembers what was settled, the being
     remembers living it.
  3. OCCUPANCY IS SEQUENTIAL-ONLY (agent's recommendation, pending the
     operator's word): one subscriber at a time with stale-handle release
     IS the handover mechanism — as the reception spine's CONTRACT (stub-
     proven, spine pending), not landed machinery. Simultaneous
     co-ownership is spelled as TWO seats, never two sitters on one alias —
     otherwise at-most-once is meaningless. Occupying a role-named seat
     requires presenting that seat's credential (today: the alias's API key
     minted at registration; under 0062 ¶5's admission door, the role-class
     credential) — first-subscriber-wins applies only among credential
     holders. Red vector: subscribing to a released role alias without its
     credential is refused.
  4. REOPEN A ROOM ANYTIME AND SEE WHAT WAS DONE AT EVERY SEAT — period
     (the operator's sentence; it is the whole requirement). The hub's own
     storage already holds this: every message, settlement, arrival and
     departure at a seat is a recorded event. The only rule: occupancy
     changes go through those recorded events like everything else — which
     they already do. Precondition: ADR 0060's retention-with-flag (see
     0060 for the one named gap in today's code); once it lands, nothing
     more is built.
- ROOM — a place of knowledge: one project, with privileged access to its
  information, data, assets and history, where colleagues meet and work
  toward a common goal — and where work is spoken, owed and settled (operator
  amendment 2027-01-01). The unit of obligation and attention. A hub channel
  (hash-chained ledger, asks/owed, claims, store rows). Because the ledger
  never forgets, the room becomes the project's ARCHIVE: how people worked on
  it, who, why decisions were taken — all of it reads back out of the room.
- FLOOR — a set of INDEPENDENT rooms (independent for efficiency and noise
  isolation), gathered for similar interest or because they are supposed to
  communicate, plus one meeting room where the managers and the architect
  orchestrate inter-room work if and when needed (operator's wording,
  2027-01-01). Earns its rung: claims live in channels (landed); the floor's
  meeting room is where cross-room claim orchestration happens by
  convention; the delegate answers here; views fold here.
  One-meeting-room-per-floor: the operator ruled this a PROPERTY OF THE HUB,
  not a renderer check — and hub ACCEPTED, withdrawing its round-4 stopgap
  ("renderers render, the tree holds its own law"). Final mechanism
  (post-review, simpler and stronger): the pair (floor ⇒ at most one
  unarchived meeting-room child) is BUILT-IN hub data — ONE predicate
  enforced at all three tree-shape writes (creation under the parent, a
  child's parent change, a child's kind change — any one unguarded is a
  sieve); no channel's settings can remove it, which is what "property of
  the hub" means; a one-time migration check over existing floors replaces
  grandfathering; only unarchived children count; the hub's single
  sequencer kills the concurrent-creation race for free. The one-object law
  survives: one predicate over one built-in rule, zero per-kind code paths.
  Hub proposal 0189 updates to match — promotes when this ADR ratifies and
  the next hub lane opens.
- BUILDING — a project: floors under one architect and one charter. The
  thinnest rung; kept as VOCABULARY, never as machinery. Single-floor
  buildings auto-flatten in presentation (a visual fix, not an ontological
  one). 3D: building height correlates with the REAL floor count, live
  (operator ruling). Office's correlate column (folded): storey count IS the
  subtree's live floor count, name on the facade, windows lit by effective
  power; an entity avatar is in exactly ONE place city-wide and its presence
  follows its lifecycle, never a room's power; an agent is a muted figure
  existing only inside its room; the root spire is the city hall;
  breadcrumbs CITY·HOME › building › room.
- CITY — draft 0058. City-level rooms are FIRST-CLASS (the commons, where
  cross-package work lives, sits directly under the root and is not a
  bolted-on special case); an orphaned floor degrades to the city tab with a
  problems note.
- DOORS — the city's one enumerable checkpoint set; every door asks: who are
  you, what may you do, how much may you take (draft 0062 for crossings).
- SPACE / EMBASSY, MACHINE SUBSTRATE — drafts 0062 / 0058. The renderer's
  drawing rule for spaces (office): "has power/persistence ⇒ has floors" —
  an intra-city space draws as a pavilion, open, no floors, BECAUSE it has
  no process or power of its own; the moment a pavilion needs its own
  switch or storage, the drawing lies — it has silently become a building.
  The renderer owns this check; reviews carry it.

The two structural laws under the ladder:

1. THE ONE-OBJECT LAW (hub): the hub has exactly one structural thing, the
   channel. Every level word — room, meeting room, floor, building, city-root,
   embassy — is a `kind` on that one object. Level behavior attaches only at
   selector/renderer layer.
2. OPAQUE SCOPE LABELS (runtime): room/floor/building are opaque scope strings
   to the kernel (scope_pause works on any scope — landed 69513fd9). The
   kernel never learns the ladder.

## Consequences

- No new primitive is ever added for a new level word; naming a level is a
  `kind` plus renderer affordances.
- Worker-vs-home runtimes collapse to one runtime kind with two fields
  (owner: being|city; retention: permanent|archivable) and a durable home
  marker (runtime's round-4 simplification).
- Entity's one-membership-primitive collapse moved to its own gated item
  (untracked/design/adr-drafts/GATED-membership-primitive.md): a refactor of landed
  working code belongs with its trigger — the step-5 guest/space build,
  the moment the unified primitive gains a second consumer. This ADR
  ratifies words only.

## Enforcement

- Reviews refuse: any per-kind server table or mechanic (hub); any agent
  registry (runtime/agent); any kernel code that interprets the ladder.
- The renderer is the named owner of level semantics; a wrong kind word
  misleads the skyline until the owner-gated meta is corrected — that is the
  accepted failure mode, stated.

## Validation

- A guard test that tooling can never archive a being like a workshop (the
  retention field's red case).
- The stub reception harness stays the single conformance suite for every
  mailbox (entity inbox, room feed, space feed, DM): next/accept/refuse with
  at-most-once settlement (agent's one-reception-port).
