# Phase 3 — Active Testing Report (Local Lab)
Target: OWASP Juice Shop v20.5.0, http://127.0.0.1:3000 (user's own VM, own lab)
Date: 2026-12-10 · Authorization: user approval "SETUJU PHASE 3" for six categories:
Injection, Broken Access Control, Broken Authentication, XSS, Sensitive Data
Exposure, Security Misconfiguration. Test accounts: two researcher accounts created
in the lab (phase3a*/phase3b*@test.local). Evidence: evidence.json in this folder +
the application's own challenge tracker, which independently corroborates 5 solves.

## Results by category

### 1. Injection — CONFIRMED (2)
- SQLi login bypass: POST /rest/user/login with email `' OR 1=1--` returned 200 and
  an authenticated session; the app solved its "Login Admin" challenge.
- SQLi in product search: normal query "apple" → 3 results; `' OR '1'='1` → 46
  results (full table). A lone quote → HTTP 500 leaking `SQLITE_ERROR` in the page.

### 2. Broken Access Control — CONFIRMED (2), 1 control verified working
- Basket IDOR: user B's token read user A's basket (GET /rest/basket/6 → 200,
  product "Apple Juice (1000ml)" visible). App solved "View Basket".
- Non-admin user list: GET /api/Users with a regular user's token → 200, 26 user
  records returned, first record admin@juice-sh.op.
- Negative: the same basket without any token correctly returns 401.

### 3. Broken Authentication — CONFIRMED (2)
- No lockout/rate limiting: 20 consecutive wrong passwords on the researcher's own
  account → all 401, no 403/429/captcha; correct password immediately after → 200.
- Session not invalidated on logout: after GET /rest/user/logout, the same token
  still accessed the owner's basket (200). Server-side invalidation does not occur.

### 4. XSS — Stored CONFIRMED (data layer); Reflected NOT PROVEN via API
- Stored: PUT /rest/products/1/reviews accepted `<script>alert('phase3-xss')</script>`
  (201) and the payload is stored and served verbatim, unencoded, in the review
  record. Caveat stated honestly: execution in a victim browser was not
  independently re-verified in this session because no browser available to the
  agent can reach the VM's localhost; the stored, unencoded payload in an app whose
  frontend renders reviews is the demonstrated evidence.
- Reflected/DOM via /rest/track-order/<payload>: returned HTTP 500 (SyntaxError
  page) with the payload reflected only HTML-encoded in the error title. NOT
  counted as a confirmed reflected XSS on this evidence.

### 5. Sensitive Data Exposure — CONFIRMED (3)
- GET /ftp/ → 200 directory listing exposing backup files (coupons_2013.md.bak,
  package-lock.json.bak, and others).
- Backup download via poison null byte: GET /ftp/coupons_2013.md.bak%2500.md → 200
  (direct .bak request is 403; the extension filter is bypassable). App solved
  "Forgotten Sales Backup" and "Poison Null Byte" (the latter is catalogued by the
  app under Improper Input Validation — adjacent to, not inside, the six approved
  categories; it emerged from this approved test and is recorded transparently).
- GET /rest/admin/application-configuration without any token → 200, full app
  configuration returned.

### 6. Security Misconfiguration — CONFIRMED (2)
- Verbose errors: SQL errors and stack details returned to the client (see #1);
  app solved "Error Handling".
- Missing response headers on the app root: Content-Security-Policy absent,
  Strict-Transport-Security absent, Referrer-Policy absent. Present and correct:
  X-Frame-Options, X-Content-Type-Options.

## Corroboration (app's own challenge tracker, after the session)
Solved (5): Error Handling (Security Misconfiguration) · Forgotten Sales Backup
(Sensitive Data Exposure) · Login Admin (Injection) · View Basket (Broken Access
Control) · Poison Null Byte (Improper Input Validation).

## Method & limits
- All requests went to 127.0.0.1:3000 only; volume was minimal and manual
  (scripted single requests, no scanner, no fuzzing, no DoS-shaped traffic).
- Only researcher accounts and the lab's seeded data were touched; the admin
  session obtained via SQLi was used only to confirm identity, nothing was
  modified with it.
- Not tested (out of the approved six or requiring tooling not installed):
  DOM XSS execution in a real browser, XXE, vulnerable components, CSRF,
  cryptographic storage, and the LLM challenges (Ollama absent, per Phase 2 note).
- The lab is intentionally vulnerable training software: these findings describe
  the lab, not any real-world system, and are for methodology validation.
