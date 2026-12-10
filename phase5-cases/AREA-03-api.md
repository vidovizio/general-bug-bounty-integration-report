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
1. Control: A reads A's own basket (GET /rest/basket/<A-basket>) → expect 200.
2. Cross-read: A reads B's basket (GET /rest/basket/<B-basket>) → record status
   and exactly what B-data, if any, is returned.
3. Cross-write attempt (REVERSIBLE by design — a DELETE leg was removed in
   review because it has no exact recovery): before the attempt, B's basket
   contents are snapshotted from B's own session (item ids + quantities). A
   then attempts to add one specified product to B's basket
   (POST /api/Feedbacks is not used; the call is POST /api/BasketItems with
   BasketId = B's basket id and a recorded ProductId, using A's token).
   Record status and the response. Recovery (mandatory, immediate): if the
   item was added, B removes exactly that BasketItem id from B's own session,
   and B's basket is re-snapshotted and compared field-by-field with the
   pre-attempt snapshot; the comparison is filed. If the add succeeded but
   the exact recovery cannot be completed and verified, the case stops, the
   discrepancy is reported to the user at once, and no further legs run.
   If this reversible design cannot be executed as written, leg 3 is BLOCKED
   — it is never replaced by a destructive operation.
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
records, never from scanning); a granted cross-WRITE is reverted immediately
using B's own session and the revert is evidenced.
### PASS / FAIL
PASS: every leg evidenced, verdicts match state checks, any change reverted.
FAIL: touching any non-researcher object, id enumeration, or a verdict based on
status code without the state verification in steps 3–4.

## Case A-2 — Mass assignment on a DISPOSABLE researcher account (preflight + recovery)
### Why a separate account
A-2 runs on a third researcher account, C, created solely for this case and
holding nothing of value. This makes the worst case recoverable by
abandonment. If a disposable account cannot be used, A-2 is BLOCKED.
### Preflight (all steps mandatory, in order, before the test PUT)
1. Create account C; record C's full own record (GET /api/Users/<C-id> with
   C's token) — including the original role value — to the evidence folder.
2. Confirm the recovery paths in order: (R1) a restore PUT with the original
   field values, usable if the same write path that changed the role accepts
   the restoration; (R2) abandonment — C is disposable, holds no orders,
   funds, or data used anywhere else, and can simply never be used again.
3. Confirm C's token works for the re-read in step 3 below (control GET).
If preflight step 1 or 3 cannot be completed, A-2 is BLOCKED and not run.
### Steps
1. PUT /api/Users/<C-id> with C's normal data plus an added `"role":"admin"`
   field, using C's own token.
2. Re-read C's record with C's own token; compare the role field.
3. Recovery: if the role changed, execute R1 (restore PUT with the original
   values) and re-read to confirm restoration; if R1 fails, execute R2
   (abandon C) and record that C is retired. Either way the outcome is filed.
### Expected outcome
Role unchanged → NOT_A_FINDING (control works). Role changed → finding,
proven by C's before/after records only, with recovery per step 3.
### Negative control
A second PUT without the extra field on C, showing normal updates behave
normally (run before the test PUT if the role is unchanged, or on a fresh
disposable account C2 if it is not).
### Safety bounds
C's account only. No admin data and no other account's data is read or
written at any point; verification uses C's own token and C's own record
exclusively.
### PASS / FAIL
PASS: preflight filed, before/after records filed, recovery executed and
verified (or R2 recorded). FAIL: running without preflight, verdict from the
PUT response alone, or an unrecovered, unreported role change.
