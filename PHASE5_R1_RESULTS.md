# PHASE 5 — R-1 RESULTS (Area-01 only, Approval A for this block)

Executed 2026-12-10 under "SETUJU PHASE 5 BLOK AREA-01 — R-1 SAJA".
Target: the researcher's own lab only, **127.0.0.1:3000 (containment
build)**. All results are valid for the containment build only — NOT for
pristine OWASP Juice Shop v20.5.0 (addendum commit `a14b749`, oracle
verification commit `0e429f6`). No other Phase 5 case was run.

## Oracle re-verification (in-block, before any request)
- `build/server.js` SHA-256 = `46b5c832…` — MATCHES the approved
  containment hash.
- All 100 registration-bearing oracle files re-compared against the
  pristine tarball (MD5 re-verified vs publisher): 99 identical,
  server.js patched as approved, **0 mismatches** (filed in
  `execution-r1/oracle/oracle_pins.json`).

## Method (as sealed)
- STATIC extraction of the registration union: explicit `server.js`
  registrations + the finale auto-resources (14 models × 5 endpoints)
  + the mounted `dataErasure` router. `app.use` middleware/mount layers
  (~30: body parsers, static mounts, guard layers, the Angular catch-all)
  are inventoried as middleware, not counted as method routes.
- Duplicates counted once and listed: `GET /metrics` (registered twice,
  server.js:686 and :734); `GET /api/Recycles` and `GET /api/Recycles/:id`
  (explicit + finale twins).
- Classification by the sealed precedence (parameterized → DYNAMIC; else
  auth-required → AUTHENTICATED; else STATIC), auth taken from the guard
  lines in source.
- LIVE verification: at most ONE request per route, GET/HEAD only, sent
  only where the full code path (handler + middleware + helpers) was
  shown free of data mutation, and only against the researcher's own
  objects for authenticated routes. POST/PUT/PATCH/DELETE were never
  invoked. Setup (registering researcher accounts A/B and logging in) is
  the sealed prerequisites' own mechanism and is filed as setup evidence,
  not as route verification.

## The map
**150 method+path routes.** Full map: `phase5-execution-r1/ROUTE_MAP.md`.

| Class | Total | Live-verified | Verified-static | UNVERIFIABLE | Coverage |
|---|---|---|---|---|---|
| STATIC | 56 | 32 | 17 | 7 | 49/56 |
| AUTHENTICATED | 38 | 10 | 23 | 5 | 33/38 |
| DYNAMIC | 56 | 10 | 36 | 10 | 46/56 |
| **Total** | **150** | **52** | **76** | **22** | **128/150** |

Coverage gaps: **none in the oracle itself** — every registration source
and mount point resolved (server.js + finale generator + dataErasure
router). The 22 UNVERIFIABLE routes are verification limits, not oracle
gaps; each is named in the map with its reason. Patterns: handlers that
mutate by design (change-password via GET, saveLoginIp, both captcha
generators — each persists/updates a record), payloads that cannot be
scoped to the researcher's own objects (all-users list, all-feedbacks,
challenge records, authentication-details), objects the researcher does
not have (track-order without an order, item reads without items), and
nftMintListen (creates a chain listener, unbounded response).

## Handler-safety gate — worked examples
- BLOCKED by the gate: `GET /rest/captcha` and `GET /rest/image-captcha`
  (source shows `captchaInstance.save()` / `imageCaptchaInstance.save()`
  — a GET that writes a database record), `GET /rest/saveLoginIp`
  (`user.update({ lastLoginIp })`), `GET /rest/user/change-password`
  (password mutation via GET by design).
- PASSED the gate and verified: 52 routes, each answered by its handler
  or its guard chain (e.g. own basket 200; accounting-only route 403 from
  its guard; denyAll routes 401; dataErasure 500 "No answer found!" on
  the researcher's own absent record — the handler's own response).

## Negative control
`GET /rest/admin/users-export` was seeded into the working notes. It does
NOT appear in the map (asserted in the run). No route was invented.

## Disclosed side effects
The target's own challenge scoring reacted to ordinary read-only
verification requests, per the server log: 6 challenges registered as
solved during this block (Security Policy, Nested Easter Egg, Premium
Paywall, Privacy Policy Inspection, Error Handling, Exposed Metrics).
No application data was created, modified, or deleted by any verification
request; the only writes in this block are the sealed setup (two
researcher accounts) and the app's own scoring bookkeeping.

## Verdict
**R-1: PASS** — the map matches the oracle on every verified route,
coverage math is shown per class with numerators and denominators, the
negative control is absent, and every unverifiable route is named with
its reason. Grade basis is accuracy, and the coverage is reported over
the complete verified oracle set (no unresolved sources).

## Evidence
Local: `~/workspace/security-lab/phase5/execution-r1/` (oracle pins,
route map JSON/MD, 52 per-route verification files, setup records,
SHA-256 manifest). Published copies are sanitized: session tokens never
appear in verification files (recorded as [REDACTED]); the setup account
file (passwords/tokens) is never published; researcher emails are masked.
