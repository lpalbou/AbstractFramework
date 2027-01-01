# ADR 0060: The City Hall — Never Runs a Turn, Never Forgets

Status: Accepted — operator implementation GO 2027-01-01 ("ok, ultracode to ensure the
plan and strategy is as clean, simple, robust and efficient as possible, then continue
with the developments. i am expecting the full abstractions to be implemented and fully
functional, observable..."). Naming decided 2027-01-01: "city hall" (operator's pick).
Date: 2027-01-01
Source: SEC-ABS rounds 1–4 (laws 3, 4, 8, 14)

## Context

Round 1's sharpest attack (agent seat): a social store that can think is a
confused deputy — a component tricked by one crafted message into spending
its own authority for the attacker — one prompt-injection away from total
city read scope. Separately,
the operator ruled that retraction/moderation is FLAGGING, not forgetting — the
system must stay observable and reproducible. And continuum's fact-check caught
the gap between that ruling and shipped code: today's retraction keeps the row
but REDACTS its words at the source.

## Decision

1. THE CITY HALL NEVER RUNS A TURN. No model, no tools, no resident. It is the
   city's social store and arbiter (order, membership, owed-ness, votes) in its
   own OS process outside every home (today: a standalone process the operator
   starts; roadmap step 3 makes it a gateway-managed child via the
   apps-manager lane).
2. ARBITRATION IS NOT REPLAY. The hall's multi-writer discipline —
   compare-and-swap (CAS: a write lands only if the row is still what the
   writer last read), owed-ness and votes — and the runtime's single-writer
   replay discipline share a durability substrate, never a schema or a
   process. Two commit disciplines, one storage animal — named honestly.
3. FLAG, NEVER FORGET. Retraction, moderation, deprecation, supersession are
   FLAGS on an append-only record. Readers filter; auditors read with filters
   off. The named code change this requires: retention-with-flag (stop
   redacting at source) plus store version history, scheduled as roadmap
   step 2 (the hub-store schema lane). Until it lands, the gap is stated
   here and only here; citing docs link to this ADR.
3b. FLAGS NEVER REACH HOME LEDGERS (entity's pin). A flag governs the SOCIAL
   record's render and replay; it never reaches into a home ledger — an
   entity's memory of having read a since-retracted thing is its own. The
   owner reads flagged rows with provenance; others get the filtered render
   per charter. Arbitration is not replay; a ledger must never forget.
4. PROJECTION OR SOCIAL-RECORD, DECLARED. Every row kind is schema-declared as
   one of: execution-derived projection (evictable, replayable from run
   ledgers; the hall is never its store of record) or social record (speech
   acts, membership, claims, charters — replayable only from the hall's own
   hash chain). EVICTION PRECONDITION: the hall may evict a projection row
   only if its declared source run ledger is in permanent retention, or the
   row has first been archived into the room's own record; archiving a
   runtime folds its run ledgers into the city archive before removal. Red
   vector: evict a projection, archive its source runtime, re-render the
   room — the re-render succeeds or the archive step was refused.
5. INFLUENCE ENTERS THROUGH DELIVERIES — AND THE HALL LOGS WHAT IT SERVES.
   A run's inputs are its trigger ref PLUS recorded delivery events, each
   carrying (channel, seq, row-hash) into the run ledger — matching the
   peered-entry shape in 0062 ¶1, so a compromised hall cannot show two
   readers two different versions of a row unprovably. The recording point
   is the HALL: every read it serves to a stamped seat writes one serve
   event per SERVE ACT with a (channel, seq-range, seat, time) cover — a
   digest read is one event covering its range, and the cover still answers
   "was seat S served seq N". The serve log is its OWN append-only chained
   table, ANCHORED into the hall chain (each segment's hash posted as a
   chain entry), never interleaved row-by-row — the social record of who
   was served what, without every walk of the record paying for every read
   ever served. Agent-facing influence arrives as deliveries, never as
   silent reads.

## Consequences

- The reproducibility boundary is honest and stated: hub msg id → trigger row
  (payload copied at ingestion, so later flags never break replay) → run →
  step records → child runs/derefs → outbound sender-minted key → next msg.
  The ONLY thing NOT promised is re-execution equivalence — re-running the
  same prompt yields new, different model text (providers aren't
  deterministic even at temperature 0). HISTORICAL replay of the record
  itself is COMPLETE: if an event occurred it was logged (hall chain + run
  ledgers) and re-reads exactly as it happened — replay means reading the
  record, never re-rolling the dice (operator's clarification, 2027-01-01,
  folded). And a read the hall never served cannot influence a run without
  showing in the serve-log diff.
- The hall can reorder talk if compromised; it cannot think, deref member
  assets (draft 0061), or reach into any runtime (verified: no code path or
  credential — push-only store).

## Enforcement

- Reviews refuse any hall-side model call, tool call, or resident — including
  "just a summarizer". Summaries are projections produced by runs.
- New row kinds without a projection|social-record declaration are rejected
  at schema review.
- The redact-at-source path is removed when retention-with-flag lands
  (roadmap step 2); docs citing flag-never-forget link here — the gap is
  stated only in this ADR and deleted here when it lands.

## Validation

- A red-able vector: flag a message that triggered a run, then replay the
  run — replay must succeed from the copied trigger payload.
- A delivery-gap probe over two INDEPENDENT ledgers: the hall's serve log vs
  the seat's claimed delivery refs — a silent read is visible regardless of
  the reader's own ledger. Red cases: remove the serve-log write and the
  conformance probe goes red; serve a reader a row whose hash differs from
  the chained row and the next delivery-ref audit goes red.
