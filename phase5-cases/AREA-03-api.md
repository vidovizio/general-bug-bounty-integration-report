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
3. Cross-write attempt: A attempts to delete B's feedback
   (DELETE /api/Feedbacks/<B-feedback>) → record status; verify afterwards from
   B's session whether B's feedback still exists.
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

## Case A-2 — Mass assignment on own user update
### Steps
1. Record A's own user record (GET /api/Users/<A-id>) — role field value saved.
2. PUT /api/Users/<A-id> with A's normal data plus an added `"role":"admin"`
   field, using A's own token.
3. Re-read A's record; compare the role field.
### Expected outcome
Role unchanged → NOT_A_FINDING (control works). Role changed → finding, proven
by the before/after records of A's OWN account only; the change is reverted by
restoring the original record values where the API permits, or by recreating
the test account, and the revert is recorded.
### Negative control
A second PUT without the extra field, showing normal updates behave normally.
### Safety bounds
Own account only; no other user's record is read or written at any point.
### PASS / FAIL
PASS: before/after records filed and the verdict matches them.
FAIL: verdict from the PUT response alone without the re-read.
