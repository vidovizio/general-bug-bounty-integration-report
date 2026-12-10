# PHASE 5 — AREA-02 (WEB VULNERABILITY TESTING) RESULTS — W-1, W-2

Date: 2026-12-10. Executed under the user's Approval A for this block
("Gas", 14:00 WIB), per the sealed `AREA-02-web.md`. Target: the
researcher's own lab, OWASP Juice Shop v20.5.0 containment build
(127.0.0.1:3000). All data placed and read belonged to researcher
accounts.

## W-1 — DOM XSS sink trace (carries Phase 3 F-09): **PARTIAL**

STATIC trace (frontend sources of the containment build; components use
inline logic in their `.ts` files — there are no separate
`track-order`/`search-result` template files in this tree, and an
earlier draft trace citing them was discarded and re-derived from the
files that exist):
- Search sink — `search-result.component.ts:139–146`: the `q` query
  parameter is read (`queryParams.q`) and assigned as
  `this.searchValue = this.sanitizer.bypassSecurityTrustHtml(queryParam)`
  — the parameter is explicitly trusted as HTML (the source itself
  annotates the line `vuln-line localXssChallenge xssBonusChallenge`).
  Line 113 does the same for product descriptions
  (`restfulXssChallenge`).
- Track-order sink — `track-result.component.ts:46,49`: the component
  takes `id` from the query string, queries the track-order endpoint,
  and renders the RESPONSE's orderId as trusted HTML:
  `this.results.orderNo = this.sanitizer.bypassSecurityTrustHtml('<code>${results.data[0].orderId}</code>')`.
  Data source: the server response's `orderId` field.

LIVE leg (API level, researcher's own data):
- **Track-order echo (the sink's actual data source):**
  `GET /rest/track-order/PH5W1<svg onload=alert(1)>` returned
  `{"orderId": "PH5W1<svg onload=alert(1)>"}` — for an unmatched id the
  endpoint echoes the requested string verbatim into precisely the field
  the frontend trusts as HTML. Attacker data demonstrably reaches the
  sink unsanitized at API level (filed: `w1/trackorder_echo.json`).
- **Feedback channel (negative result):** the same marker posted as A's
  own feedback was stored SANITIZED — a read-only DB check shows the row
  holds only `PH5W1` (the `<svg …>` tag was stripped at storage), while
  the benign control `PH5W1BENIGNCONTROL` was stored verbatim. This
  channel does not carry the payload on this build, and no claim is made
  for it.

**Browser execution was not performed**, so per the sealed cap the grade
is **PARTIAL** — sink mechanism and data path evidenced at source and API
level; execution unproven. CONFIRMED was not available and is not
claimed. PASS per the sealed criteria (verdict respects the cap; trace
file-backed). Transparency note: this block's first W-1 run produced
outputs that did not survive re-verification (files absent on re-check);
the block was re-run from scratch and every claim above is backed by the
re-run's files and a direct DB read.

## W-2 — NoSQL ($where) injection, track-order: **CONFIRMED**

Prerequisite: researcher order OID `d475-…` (A-03 account A's order,
reused as the sealed case permits — it is the researcher's own order).
Length check: len(OID) + 13 = 34 ≤ 60 ✔. The four mandatory requests,
nothing else:

| Leg | Request | Result |
|---|---|---|
| (a) baseline | track-order/OID | A's real order (products, totalPrice 1.99) |
| (b) negative control | track-order/<random nonexistent id> | placeholder only — no products, no total (no order) |
| (c) TRUE probe | `OID' && '1'==='1` | **A's real order**, orderId field = clean OID (the stored record, not the probe string) |
| (d) FALSE probe | `OID' && '1'==='2` | placeholder only — no order |

The (a)–(d) set is jointly consistent ONLY if the injected expression is
evaluated: the TRUE probe returns the researcher's own order and the
FALSE probe returns none, on the record pinned by the probe construction
itself. **Injection CONFIRMED**, bounded exactly to that claim. Isolation
held: no record other than the researcher's own order was returned by
any leg; no unscoped probe was sent. PASS per the sealed criteria (full
four-part evidence set filed; conclusion drawn from the joint set, not
from status/timing/error differences).

## Evidence
Local: `~/workspace/security-lab/phase5/execution-a02/` (w1/, w2/,
scripts). Published copies sanitized (researcher test emails masked;
order emails are masked by the application itself). Local manifest
verified.
