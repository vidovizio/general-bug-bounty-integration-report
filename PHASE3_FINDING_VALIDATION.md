# Phase 3 — Finding Validation (Evidence Audit Remediation)
Date: 2026-12-10 · Target: OWASP Juice Shop v20.5.0, local lab (127.0.0.1:3000)
Basis: PHASE3_TEST_REPORT.md + evidence.json (round 1, file) + same-session follow-up
verification (round 2, transcribed in PHASE3_EVIDENCE_SANITIZED.json).
No new testing was performed for this audit. Published evidence: PHASE3_EVIDENCE_SANITIZED.json.

Classification key — CONFIRMED: demonstrated with recorded evidence. PARTIAL: a real
defect demonstrated, but a claimed element (e.g. full impact) not demonstrated.
NEEDS_VALIDATION: plausible, not yet demonstrated either way. NOT_A_FINDING: the
evidence shows the claim does not hold (or a control works as intended).

Severity is assessed separately at the end, qualitatively, as production-equivalent
bands. **No numeric CVSS score is assigned to any finding**: the target is a training
lab with fictional data and no real users, so the impact inputs a CVSS score requires
do not exist; printing one would be a number without a basis.

---

## F-01 — SQL injection in login (authentication bypass) — CONFIRMED
- Request: `POST /rest/user/login` body `{"email":"' OR 1=1--","password":"whatever"}`
- Response: HTTP 200 with an authenticated session token issued.
- Reproduction: reproduced in round 1; corroborated independently by the app's own
  challenge tracker solving "Login Admin" in the same session.
- Impact (demonstrated): full authentication bypass yielding an admin session.
- Evidence limits: the session's identity fields in evidence.json are null (that
  version's whoami reads the cookie, not the Bearer token), so identity rests on the
  200 + token issuance + the tracker solve, not on a captured profile response.

## F-02 — SQL injection in product search — CONFIRMED
- Request: `GET /rest/products/search?q=' OR '1'='1` vs baseline `q=apple`
- Response: baseline 3 results; injected query 46 results (entire product table).
  A lone quote returns HTTP 500 with `SQLITE_ERROR` in the error page.
- Reproduction: round 1, counts and error sample recorded in evidence.json.
- Impact (demonstrated): unauthenticated read of the full searched table; error
  leakage confirms string-built SQL.
- Evidence limits: only the product table was demonstrated; no other table was read
  and none is claimed.

## F-03 — Basket IDOR / BOLA — CONFIRMED
- Request: `GET /rest/basket/6` with user B's Bearer token (basket 6 belongs to user A)
- Response: HTTP 200; contents visible ("Apple Juice (1000ml)", added by user A).
- Reproduction: round 1; tracker solved "View Basket".
- Impact (demonstrated): any authenticated user can read another user's basket.
- Evidence limits: read access demonstrated; write/modify access to another user's
  basket was not tested and is not claimed.

## F-04 — Full user list exposed to non-admin users — CONFIRMED
- Request: `GET /api/Users` with a regular user's Bearer token
- Response: HTTP 200, 26 user records; first record admin@juice-sh.op.
- Reproduction: round 1, count + first record in evidence.json.
- Impact (demonstrated): account enumeration of the entire user base by any
  authenticated low-privilege user.
- Evidence limits: only the email field was sampled for this record; the full field
  set returned per record was not archived (no raw response file — see gaps).

## F-05 — Basket access without a token — NOT_A_FINDING (control works)
- Request: `GET /rest/basket/6` with no token → HTTP 401, as intended.
- Recorded deliberately: authentication on this endpoint is enforced; the F-03 flaw
  is an authorization (ownership) failure, not an authentication failure.

## F-06 — No login lockout or rate limiting — CONFIRMED
- Request: 20 × `POST /rest/user/login` with wrong passwords on the researcher's
  own account, then one correct login.
- Response: 20 × HTTP 401 (no 403/429/captcha at any point); correct login → 200.
- Reproduction: round 1, full status-code list in evidence.json.
- Impact (demonstrated): unlimited online password guessing against an account.
- Evidence limits: demonstrated to 20 attempts only, and only against the
  researcher's own account; no third-party account was attacked or compromised.

## F-07 — Session token remains valid after logout — CONFIRMED
- Request: `GET /rest/user/logout` with token, then `GET /rest/basket/{own}` with
  the same token.
- Response: basket request after logout → HTTP 200 (boolean check recorded).
- Reproduction: settled in round 2 (the round-1 whoami check was inconclusive
  because whoami is cookie-based in this version — recorded as such, not hidden).
- Impact (demonstrated): logout does not invalidate the session server-side; a
  stolen token keeps working after the victim "logs out".
- Evidence limits: round-2 result exists as a session transcript, not a saved raw
  file (see gaps).

## F-08 — Stored XSS in product reviews — PARTIAL (execution NEEDS_VALIDATION)
- Request: `PUT /rest/products/1/reviews` with message `<script>alert('phase3-xss')</script>`
- Response: HTTP 201; a later `GET /rest/products/1/reviews` serves the payload
  verbatim and unencoded as the review message.
- Reproduction: round 2 (round 1 used POST, which does not create reviews in this
  version — evidence.json's round-1 "false" is the failed method, superseded by the
  round-2 PUT result; both are preserved in the published evidence).
- Impact (demonstrated): attacker-controlled script content is persistently stored
  and served to other users by the application.
- Evidence limits: execution inside a victim's browser was NOT demonstrated — no
  browser available to the agent can reach the VM's localhost, and no screenshot or
  DOM capture exists. The stored-XSS classification rests on verbatim storage +
  serving in an app whose frontend renders reviews.

## F-09 — Reflected XSS via track-order — NOT_A_FINDING (API variant);
## DOM variant — NEEDS_VALIDATION
- Request: `GET /rest/track-order/<img src=x onerror=alert('phase3')>`
- Response: HTTP 500 SyntaxError page; the payload appears only HTML-encoded in the
  error title. No unencoded reflection was observed.
- Verdict: the API-reflected variant is not a finding on this evidence. The known
  DOM sink lives in the frontend, which this API-level session could not exercise;
  that variant stays NEEDS_VALIDATION until a browser can reach the lab.

## F-10 — FTP directory listing exposes backup filenames — CONFIRMED
- Request: `GET /ftp/` → HTTP 200 directory listing including coupons_2013.md.bak
  and package-lock.json.bak.
- Reproduction: round 2 via curl (round 1's client errored on this route; the null
  status is preserved in evidence.json and the discrepancy is noted, not hidden).
- Impact (demonstrated): unauthenticated discovery of sensitive file names, enabling F-11.

## F-11 — Backup file download via poison null byte — CONFIRMED
- Requests: `GET /ftp/coupons_2013.md.bak` → 403 (filter works as designed);
  `GET /ftp/coupons_2013.md.bak%2500.md` → HTTP 200 (filter bypassed).
- Reproduction: round 1 (403) + round 2 (200); tracker solved "Forgotten Sales
  Backup" and "Poison Null Byte".
- Impact (demonstrated): files the application intends to block are downloadable.
- Evidence limits: the file's contents were not retained (status codes only).

## F-12 — Admin application configuration without authentication — CONFIRMED
- Request: `GET /rest/admin/application-configuration` with no token → HTTP 200,
  configuration object returned.
- Reproduction: round 1, recorded in evidence.json.
- Impact (demonstrated): unauthenticated disclosure of application configuration.
- Evidence limits: only the response's top-level key was archived, not the full
  configuration body.

## F-13 — Verbose error handling (SQL errors to client) — CONFIRMED
- Evidence: HTTP 500 responses containing `SQLITE_ERROR …` and syntax details
  (F-02 sample, preserved in evidence.json); tracker solved "Error Handling".
- Impact (demonstrated): implementation details leaked to unauthenticated users,
  materially assisting F-02-style exploitation. No standalone data impact claimed.

## F-14 — Missing security headers — CONFIRMED (configuration observation)
- Recorded on `GET /`: Content-Security-Policy absent, Strict-Transport-Security
  absent, Referrer-Policy absent; X-Frame-Options and X-Content-Type-Options
  present and correct.
- Impact: hardening gap only; no exploitation demonstrated or claimed.

---

## Severity assessment (separate, qualitative, production-equivalent)
What the same defect class would mean in a production application, judged only on
the impact actually demonstrated above. Lab context has no real data or users, so
these bands are explicitly *equivalents*, not scores for this lab instance.

| Finding | Band | Basis |
|---|---|---|
| F-01 SQLi login bypass | Critical-equivalent | Demonstrated admin session from no credentials |
| F-02 SQLi search | High-equivalent | Unauthenticated full-table read demonstrated |
| F-08 Stored XSS | High-equivalent (provisional) | Persistent script storage+serving demonstrated; browser execution not demonstrated, hence provisional |
| F-04 User list exposure | Medium-equivalent | Full account enumeration by any authenticated user |
| F-06 No lockout | Medium-equivalent | Unlimited guessing demonstrated (own account, 20 tries) |
| F-07 Token valid after logout | Medium-equivalent | Demonstrated; exploitation presupposes token theft |
| F-11 Backup download | Medium-equivalent | Blocked content retrieved; sensitivity depends on file contents (not retained) |
| F-12 Admin config noauth | Medium-equivalent | Unauthenticated configuration disclosure |
| F-03 Basket IDOR | Medium-equivalent | Cross-user read of a limited data class (basket contents) |
| F-10 FTP listing | Low-equivalent | Enables F-11; no content by itself |
| F-13 Verbose errors | Low-equivalent | Aids exploitation; no direct impact |
| F-14 Missing headers | Informational | Hardening gap, no demonstrated exploitation |
| F-05, F-09 (API) | — | Not findings |
| F-09 (DOM variant) | Unrated | Needs validation before any band can be defended |

## Evidence gaps (what does NOT exist — see PHASE3_EVIDENCE_SANITIZED.json)
1. No raw HTTP request/response archive (no intercepting proxy was installed).
2. Round-2 outputs were not saved as files at the time; they are transcribed from
   the session record and flagged as such in the published evidence.
3. No saved snapshot of the final challenge-tracker state (5 solves transcribed).
4. No browser execution proof or screenshots for F-08/F-09.
5. The F-11 file contents were not retained; F-04/F-12 response bodies were only
   sampled, not archived in full.
6. No per-request server access log was captured for correlation.
None of these gaps changes a CONFIRMED verdict above — each confirmed finding rests
on the recorded items listed in its entry — but they are the difference between
"demonstrated in session" and "independently re-checkable from files", and they are
recorded here rather than smoothed over.
