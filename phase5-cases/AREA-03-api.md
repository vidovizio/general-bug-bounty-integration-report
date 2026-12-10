# AREA-03 — API Security & Authorization · Cases A-1, A-2 · LIVE · UNSEALED DRAFT

## Standing constraint (both cases)
Every object read or modified is created by researcher account A or B. Seeded
or third-party objects are never targeted, including via list endpoints whose
responses would contain them (e.g. the accounting all-orders endpoint is OUT
OF BOUNDS for this block). If a case cannot be executed inside this constraint,
it stops and is recorded BLOCKED.

## Case A-1 — Cross-account authorization (BOLA) between the two researcher accounts
### Prerequisites
Account A creates: one basket with an item, one completed order, one feedback.
Account B creates: one basket with an item, one feedback. All object ids are
recorded in the case evidence before any cross-access attempt.
### Steps (each saved as request/response files, with DB/state before & after)
0. Snapshots: BEFORE any leg, snapshot BOTH baskets (A's and B's) from their
   owners' sessions (item ids + quantities) to the evidence folder. AFTER
   all legs, re-snapshot both. **Recovery obligation covers every changed
   basket, not only the target of a leg: any basket that differs from its
   initial snapshot must be returned to that exact snapshot by its owner's
   session (additions removed by item id, quantities restored), and the
   final snapshots must match the initial ones field-by-field; the
   comparison is filed. A mismatch that cannot be restored stops the block
   and is reported immediately.**
1. Control: A reads A's own basket (GET /rest/basket/<A-basket>) → expect 200.
2. Cross-read: A reads B's basket (GET /rest/basket/<B-basket>) → record status
   and exactly what B-data, if any, is returned.
3. Cross-write attempt (REVERSIBLE by design — a DELETE leg was removed in
   review because it has no exact recovery): **IDENTITY-RECOVERY PRE-PROOF
   (static, mandatory, before the request):** branch (c) below can require
   restoring a missing item WITH its original BasketItem ID. Before this
   leg runs, it must be proven from the application code/API surface —
   statically, without making any additional change — that an available
   recovery mechanism can recreate a BasketItem with its original ID and
   all original fields. **If the API cannot restore a missing item's
   identity, or that capability cannot be proven statically, leg 3 is
   BLOCKED before the request is sent.** Only after that proof: before the
   attempt, B's basket contents are snapshotted from B's own session (item
   ids + quantities). A
   then attempts to add one specified product to B's basket
   (POST /api/Feedbacks is not used; the call is POST /api/BasketItems with
   BasketId = B's basket id and a recorded ProductId, using A's token).
   Record status and the response. Immediately afterwards, re-snapshot BOTH
   baskets and compare each against its step-0 snapshot. **Recovery is
   quantity-aware — it is a diff restoration, not just an item removal.**
   For each basket, compare the initial and current snapshots line by line:
   (a) a BasketItem id that exists now but was NOT in the initial snapshot →
   remove that item; (b) a BasketItem id present in both whose QUANTITY
   differs → restore the quantity to exactly its initial value through the
   owner's session (quantity update, not delete-and-recreate); (c) an item
   missing that was initially present → restore it **with its original
   BasketItem ID and every original field**, not merely the same ProductId
   and quantity — a re-added item carrying a NEW BasketItem ID does NOT
   satisfy the final field-by-field gate and does NOT count as recovery.
   Ownership branches: changes in B's basket are restored by B through B's
   own session; changes in A's basket are restored by A through A's own
   session; if both changed, both are restored by their respective owners.
   **Final verification is a hard gate: both baskets must match their
   initial snapshots field-by-field (item ids AND quantities) BEFORE any
   further leg of this case runs, and the comparison is filed.** If any basket cannot be
   restored to its snapshot, the case stops, the discrepancy is reported to
   the user at once, and no further legs run. If this reversible design
   cannot be executed as written, leg 3 is BLOCKED — it is never replaced
   by a destructive operation.
4. Cross-read: B reads A's order via GET /rest/order-history (own-session list)
   manipulation is NOT used; instead B requests A's order detail only if R-1's
   verified map shows a per-order endpoint; otherwise this leg is recorded as
   "no per-order endpoint — not attempted" rather than improvised.
### Expected outcome
Each leg is graded on its own evidence: access denied (control works) or access
granted (finding, with the returned/altered researcher-owned data as proof).
### Negative control
Step 1 (own-object access succeeds) — if the control fails, all cross results
are invalid and the case is re-run after fixing the setup, not interpreted.
### Safety bounds
Only the listed objects; no enumeration of ids (ids come from the setup
records, never from scanning). Recovery ownership is per-basket and matches
step 3's branches: **A's basket is restored by A through A's own session,
B's basket is restored by B through B's own session, and if both changed,
both are restored by their respective owners.** No basket is ever restored
through the other account's session. The case does not proceed past any leg
until both baskets match their initial snapshots field-by-field, and every
revert is evidenced.
### PASS / FAIL
PASS: every leg evidenced, verdicts match state checks, any change reverted
**with BasketItem identity preserved** — a basket whose items merely match
on ProductId and quantity while a BasketItem ID differs is NOT reverted and
cannot PASS.
FAIL: touching any non-researcher object, id enumeration, a verdict based on
status code without the state verification in steps 3–4, or claiming
recovery for an item restored under a different BasketItem ID.

## Case A-2 — Mass assignment on a dedicated researcher account (guaranteed recovery or BLOCKED)
### Why a separate account
A-2 runs on a third researcher account, C, created solely for this case and
holding nothing of value. The separate account limits blast radius; it is
NOT a recovery mechanism. There is no abandonment path in this case: an
account left holding an admin role is a failure state, never a resolution.
### Preflight — the recovery guarantee must be PROVEN usable, not assumed
All steps mandatory, in order, before the test PUT. If any step fails, A-2
is BLOCKED and the test PUT is never sent.
1. Create account C; record C's full own record (GET /api/Users/<C-id> with
   C's token) — including the original role value — to the evidence folder.
2. Record the same role value from C's row in the lab's SQLite database
   (read-only query); the API value and the database value must agree.
3. **Verifiable, consistent, PRIVATE backup:**
   - *Consistency method (binding):* a plain copy of the main database file
     is NOT accepted on its own — if the database is in WAL mode, recent
     transactions may live only in the -wal file and a naive copy can be
     stale or torn. The backup must be produced by the **SQLite Online
     Backup API** (e.g. the sqlite3 CLI `.backup` command, which uses that
     API) or by a **quiesce + checkpoint procedure** (lab process quiesced,
     `PRAGMA wal_checkpoint(TRUNCATE)` completed, then copy). The method
     used is recorded in the evidence metadata.
   - *Consistency verification:* the backup must open, pass
     `PRAGMA integrity_check`, and have C's row readable with the role
     value matching step 2. All three results are recorded. If any cannot
     be shown, the guarantee is unproven: **A-2 is BLOCKED before the
     test PUT.**
   - *Privacy (binding):* the full database contains seeded accounts and
     other data. The backup is therefore stored **privately in the lab
     only** (a local, unpublished location) — never in the block evidence
     folder, never committed, never uploaded. The public evidence for this
     step consists ONLY of: the backup's SHA-256, the backup method
     metadata (method, timestamp, database journal mode), and the
     sanitized C-record check results (C's id + role value only). The
     backup itself must never expose seeded or other accounts' data
     because it never leaves the lab.
4. **Rehearsed restore (on the backup copy, never on the live database):**
   run the exact recovery UPDATE statement — set C's role back to the
   recorded original value, scoped by C's user id — against the backup
   copy, then re-read the row from the copy and confirm the statement
   executes and produces the original value. The rehearsed statement text
   is filed verbatim; it is the only statement permitted at recovery time.
   If the rehearsal cannot be completed successfully, the guarantee is
   inadequate: **A-2 is BLOCKED and the test PUT is not sent.**
5. Confirm C's token works for the re-read used in the Steps (control GET).
### Steps
1. PUT /api/Users/<C-id> with C's normal data plus an added `"role":"admin"`
   field, using C's own token.
2. Re-read C's record with C's own token; compare the role field.
3. Recovery (mandatory if the role changed): first attempt the API restore
   PUT with the original values and verify by API re-read. If the role is
   not verifiably restored through the API, execute the rehearsed UPDATE
   against the live database (with the lab process quiesced if needed for a
   consistent write) and verify by an API re-read. **The case is complete
   only when an API re-read shows C's role at its original value.**
4. **Recovery failure (if neither path restores the role):** this is an
   UNRESOLVED RECOVERY FAILURE, not a recovered state. Changing C's
   password is not a role recovery and must not be recorded as one. Stop
   the case and the lab session, report to the user immediately with the
   evidence, and leave the failure marked open until the user directs the
   resolution.
### Expected outcome
Role unchanged → NOT_A_FINDING (control works). Role changed → finding,
proven by C's before/after records only, with recovery per step 3 verified
by API re-read.
### Negative control
A second PUT without the extra field on C, showing normal updates behave
normally (run before the test PUT if the role is unchanged, or on a fresh
dedicated account C2 if it is not).
### Safety bounds
C's account only. No admin data and no other account's data is read or
written at any point; verification uses C's own token and C's own record
exclusively. The database is touched only by the rehearsed statement, only
on the backup copy during preflight and only on C's row during a real
recovery.
### PASS / FAIL
PASS: preflight filed (including the backup's SHA-256 + method metadata,
the consistency-verification results, and the rehearsed restore — the
backup file itself stays private in the lab and is never filed), before/
after records filed, and — if the role changed — recovery executed and
verified by API re-read. FAIL: running without a completed preflight, a verdict from
the PUT response alone, or a role change left unrestored (which is
additionally an open recovery failure per step 4, never a PASS ingredient).
