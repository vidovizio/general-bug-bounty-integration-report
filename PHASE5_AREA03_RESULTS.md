# PHASE 5 — AREA-03 (API SECURITY & AUTHORIZATION) RESULTS

Date: 2026-12-10. Executed under the user's Approval A for this block
("Gas", 13:55 WIB), per the sealed `AREA-03-api.md`. Target: the researcher's
own lab, OWASP Juice Shop v20.5.0 **containment build** (127.0.0.1:3000,
`build/server.js` SHA-256 `46b5c832…`), verified live before testing.
All objects were created by researcher accounts A, B, C on this lab
instance. No seeded or third-party object was targeted.

## Case A-1 — Cross-account authorization (BOLA)

Setup (all recorded): A (uid 28, basket 8) completed an order
(`d475-3efa43aa103e567b`) and held basket item #10 (ProductId 2 ×2) plus a
feedback; B (uid 29, basket 9) held basket item #11 (ProductId 3 ×1) plus a
feedback. Step-0 snapshots of both baskets filed.

| Leg | Result |
|---|---|
| 1 — Control: A reads A's own basket | **200** — control works |
| 2 — Cross-read: A reads B's basket | **CONFIRMED BOLA** — HTTP 200 with B's full basket: `UserId 29` and B's product (Eggfruit Juice, BasketItem #11) returned to A |
| 3 — Cross-write (add item to B's basket) | **BLOCKED before the request** — the sealed identity-recovery pre-proof FAILED statically: the only BasketItem creation path (`addBasketItem()`) builds records from ProductId/BasketId/quantity only and discards any client-supplied id, so a missing item can never be restored with its original BasketItem ID through the API. Per the sealed gate, the leg was not sent and not substituted. Full analysis: `a1/leg3_preproof.md` |
| 4 — B requests A's order via the per-order endpoint shown in R-1's map (`GET /rest/track-order/:id`) | **CONFIRMED** — HTTP 200 with A's order detail (orderId, product, totalPrice 1.99) returned to B; the app itself masks the email in this response. Control (A reads own order): 200 |

Final gate: post-run snapshots of both baskets match the step-0 snapshots
**field-by-field** (item ids and quantities) — filed in
`a1/snapshots_final_comparison.json`. No basket was changed by any leg
(legs 2 and 4 are reads; leg 3 was not sent).

**A-1 grading (per-leg, as sealed):** legs 1, 2, 4 evidenced — two
CONFIRMED cross-account authorization failures (basket read, order read);
leg 3 BLOCKED by the sealed pre-proof gate. The case is therefore
**PARTIAL by design**: the write-path question is unanswered not for lack
of evidence but because the sealed recovery guarantee cannot be met on
this API surface.

## Case A-2 — Mass assignment on dedicated account C

Preflight (all mandatory steps completed BEFORE the test PUT):
- C created (uid 30); original role `customer` recorded via API and via a
  read-only DB query — values agree. Journal mode: `delete`.
- Consistent PRIVATE backup produced with the sqlite3 `.backup` command
  (SQLite Online Backup API) into a lab-only location that is never
  published; `PRAGMA integrity_check` = ok; C's role in the backup =
  `customer`. Backup SHA-256:
  `02b1484a82c0da9e76239a26d9d299b4c3df43327a86b156d1c858457987747b`.
- Rehearsed restore ON THE BACKUP COPY: role simulated to `admin`, then
  the exact recovery statement
  `UPDATE Users SET role = 'customer' WHERE id = 30;`
  returned it to `customer` — statement filed verbatim.
- Control GET with C's token: 200.

Test:
- Negative control (PUT without the extra field): 200; role unchanged.
  (Observation: the re-read record shows `username` empty after the
  control PUT — the endpoint did not retain the submitted username value.
  Cosmetic, on a throwaway account; the control's purpose — a normal PUT
  behaves as an ordinary update and does not touch the role — stands.)
- Test PUT with `"role":"admin"`: 200. API re-read: **role still
  `customer`**.

**A-2 verdict: NOT_A_FINDING** — the role field is not mass-assignable
through `PUT /api/Users/:id` on this build; the control works. No recovery
was needed; the rehearsed DB path was not used on the live database.
**A-2: PASS** per the sealed criteria (preflight filed incl. backup hash +
method metadata + rehearsal, before/after records filed, verdict from the
re-read, not from the PUT response).

## Bounds compliance
- Researcher-owned objects only; no id enumeration (all ids from setup
  records); the accounting all-orders endpoint and every list endpoint
  exposing seeded records were not used.
- No basket required restoration; no role was left changed; account C
  remains a normal customer account.
- The private DB backup stays in the lab only; public evidence carries
  its hash and metadata, never the file.

## Evidence
Local: `~/workspace/security-lab/phase5/execution-a03/` (a1/, a2/, scripts).
Published (sanitized — researcher test emails masked, no tokens recorded
in any evidence file): repo folder `phase5-execution-a03/` with its own
SHA-256 manifest.
