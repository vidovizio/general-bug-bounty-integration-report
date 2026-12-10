# AREA-02 — Web Vulnerability Testing · Cases W-1, W-2 · LIVE · UNSEALED DRAFT

## Case W-1 — DOM XSS sink trace (carries Phase 3 F-09)
- Scenario: trace the track-order / search DOM sinks in the frontend source and
  demonstrate, at API level, what data reaches them.
- Steps: (1) STATIC: identify the sink and its data source in frontend/src.
  (2) LIVE: place the marker payload through the API as the researcher's own
  data and record how it is stored and served.
- Expected outcome: classification is CAPPED by the plan — at most PARTIAL
  (mechanism: data reaches the sink unsanitized) or NEEDS_VALIDATION
  (browser execution unproven). CONFIRMED is not an available grade for W-1
  without browser execution evidence.
- Negative control: a benign marker string stored the same way, recorded to show
  the channel behaves identically for non-payload data.
- Evidence: source excerpts (file + line), stored/served response files.
- PASS: verdict respects the cap and the trace is file-backed. FAIL: any wording
  claiming proven browser execution.

## Case W-2 — NoSQL (JavaScript $where) injection, track-order — LIVE, conditional
### Surface (verified from the build)
`GET /rest/track-order/:id` → `db.ordersCollection.find({ $where: "this.orderId === '${id}'" })`
(build/routes/trackOrder.js). The id is interpolated into a JavaScript
expression evaluated by MarsDB.

### Isolation design (why probes can only ever match the researcher's own order)
Let OID be the researcher's own order id (prerequisite below). The template's
first conjunct is outside the tester's control: whatever is injected, the
evaluated expression always begins `this.orderId === '<text up to first quote>'`.
The probes are built so that this first conjunct pins the researcher's own OID:
- TRUE probe id:  `OID' && '1'==='1`
  Evaluated: `this.orderId === 'OID' && '1'==='1'`
- FALSE probe id: `OID' && '1'==='2`
  Evaluated: `this.orderId === 'OID' && '1'==='2'`
Any row satisfying either expression must satisfy `this.orderId === 'OID'`, so
every result set is a subset of {the researcher's own order} BY CONSTRUCTION.
No other user's order can be returned, read, or exposed by these probes; an
unscoped probe (e.g. `' || '1'==='1`) is prohibited and is not part of this case.

### Prerequisites
Researcher account places ONE ordinary order through the normal checkout flow;
OID is taken from that order's confirmation. Length check before any probe:
len(OID) + 13 ≤ 60 (the route truncates the id to 60 chars in the default
configuration). If the check fails, W-2 is BLOCKED for LIVE and not run.

### Steps & mandatory evidence set
(a) Baseline: GET track-order/OID → returns exactly the researcher's own order.
(b) Negative control: GET track-order/<random nonexistent id, no injection> →
    returns no order.
(c) TRUE probe → returns exactly the researcher's own order (same as baseline).
(d) FALSE probe → returns no order.
All four request/response pairs saved to files.

### Expected outcome
Injection is concluded ONLY if (a)–(d) are jointly consistent: the boolean
differential on the pinned own record proves the injected expression is
evaluated. Differences in status code, timing, or error text alone never
suffice. If the route's sanitized mode strips the quotes (configuration
dependent), the probes degrade to nonexistent-id lookups; the recorded verdict
is then NOT_A_FINDING for the injection claim, with (a)–(d) as the evidence.

### Safety bounds & stop conditions
Only the four requests above; no other track-order ids are queried; no seeded
order id is ever used as a target or a control. Stop on any response containing
a record that is not the researcher's own (would falsify the isolation design —
report immediately, do not continue).

### PASS / FAIL
PASS: (a)–(d) complete, file-backed, and the conclusion matches the joint
evidence. FAIL: any unscoped probe, any missing leg of (a)–(d), or an injection
conclusion drawn from less than the full set.
