# Phase 3 — FINAL Validation (Phase 3.1 Evidence Audit Finalization)
Date: 2026-12-10 · Target: OWASP Juice Shop v20.5.0, local lab (127.0.0.1:3000)
Inputs read for this finalization: PHASE3_FINDING_VALIDATION.md and
PHASE3_EVIDENCE_SANITIZED.json. No new active testing was performed; the lab, the
skills, and the tool set were not changed. Evidence-source separation is preserved
throughout: **file** = evidence.json (round 1, saved during the session);
**session-transcript** = round-2 verification outputs transcribed from the session
record. The sanitized evidence JSON was revised in this phase (annotations only —
no recorded value altered) and republished with this document.

## The four audit corrections

### Correction 1 — F-01: separate "SQLi succeeded" from "the session was admin's"
The earlier wording merged two claims. They now stand separately:
- **SQLi succeeded — CONFIRMED (file).** The injected login returned HTTP 200 with a
  session token issued, and the app's own tracker solved "Login Admin" in the same
  session (both recorded in evidence.json).
- **The obtained session belonged to the admin — SUPPORTED, NOT DIRECTLY EVIDENCED.**
  No captured identity record exists: the whoami call returned null identity fields
  (that version reads the cookie, not the Bearer token). The admin attribution rests
  on the tracker challenge's name and purpose. Any future citation of F-01 must keep
  this split; "admin session" may not be quoted as if a profile response proved it.

### Correction 2 — F-06: rate-limit conclusion bounded to the observed window
Corrected conclusion: **no lockout, captcha, or throttling was observed within 20
consecutive failed login attempts** (20 × 401, then a successful login), all against
the researcher's own account (file). Whether a threshold exists above 20 attempts
(e.g. at 50 or 100) was not tested and is **not** claimed absent. The phrase
"unlimited password guessing" is withdrawn wherever it appeared as a demonstrated
fact; what is demonstrated is the absence of controls *within the observed window*,
which is the precondition that makes online guessing practical to attempt.

### Correction 3 — F-11: HTTP 200 ≠ proven content sensitivity
Corrected conclusion: the poison-null-byte request returned **HTTP 200, which
establishes exactly two things** — the extension filter is bypassable, and the
backup file is downloadable (403 direct vs 200 via bypass; file + session-transcript;
tracker solves corroborate). It does **not** establish that the file's contents are
sensitive: the contents were never retained or read into evidence. The finding is
therefore an **access-control failure on a protected file**, with content sensitivity
explicitly **unproven**. Any severity or impact statement for F-11 must be about the
bypass mechanism, not about data that was never examined.

### Correction 4 — F-14: HSTS removed; CSP / Referrer-Policy remain as hardening gaps
The earlier entry listed Strict-Transport-Security among "missing headers" on a
plain-HTTP localhost lab. That was a category error: **HSTS only operates over
HTTPS, so its absence on http://127.0.0.1 is not a defect and is removed from the
finding.** F-14 now stands only on: Content-Security-Policy absent and
Referrer-Policy absent (both genuine hardening gaps on any HTTP-served app), with
X-Frame-Options and X-Content-Type-Options recorded as present and correct.

## Severity review (re-checked against demonstrated impact only)
Framing tightened for the whole table: bands describe the **defect class as
demonstrated**, in a production-equivalent sense. They are not claims that this lab
instance caused that impact — the lab holds fictional data and no real users — and
no band was raised in this phase; two were qualified downward in basis (F-11, F-06).

| Finding | Final band | Tightened basis |
|---|---|---|
| F-01 | Critical-equivalent (class) | Auth bypass demonstrated; admin attribution per Correction 1 |
| F-02 | High-equivalent (class) | Unauthenticated full product-table read demonstrated |
| F-08 | High-equivalent (class), provisional | Storage+serving demonstrated; browser execution not demonstrated |
| F-03 | Medium-equivalent (class) | Cross-user read of one limited data class |
| F-04 | Medium-equivalent (class) | Full account enumeration by any authenticated user; record fields only sampled |
| F-06 | Medium-equivalent (class) | Absence of controls within 20 attempts only (Correction 2) |
| F-07 | Medium-equivalent (class) | Token reuse after logout demonstrated (session-transcript) |
| F-11 | Medium-equivalent (class) | Bypass mechanism demonstrated; content sensitivity unproven (Correction 3) |
| F-12 | Medium-equivalent (class) | Unauthenticated config disclosure; body only sampled, sensitivity of contents not fully archived |
| F-10 | Low-equivalent (class) | Filename disclosure enabling F-11 |
| F-13 | Low-equivalent (class) | Error detail leakage; aids exploitation |
| F-14 | Informational | CSP + Referrer-Policy hardening gaps only (Correction 4) |
| F-05, F-09 (API variant) | — | Not findings |
| F-09 (DOM variant) | Unrated | Awaiting validation |

No numeric CVSS scores are assigned, for the reason stated in the previous
validation: a training lab provides none of the impact inputs a score requires.

## Final status — F-01 to F-14
| # | Finding | Final status | Primary evidence source |
|---|---|---|---|
| F-01 | SQLi login bypass | **CONFIRMED** (admin attribution: supported, not directly evidenced) | file + tracker |
| F-02 | SQLi product search | **CONFIRMED** | file |
| F-03 | Basket IDOR (read) | **CONFIRMED** | file + tracker |
| F-04 | User list to non-admin | **CONFIRMED** | file |
| F-05 | Basket without token → 401 | **NOT_A_FINDING** (control works) | file |
| F-06 | No lockout/throttling | **CONFIRMED within 20 attempts** (bounded per Correction 2) | file |
| F-07 | Token valid after logout | **CONFIRMED** | session-transcript |
| F-08 | Stored XSS (review) | **PARTIAL** — storage/serving confirmed; execution NEEDS_VALIDATION | session-transcript |
| F-09 | Reflected XSS (track-order API) | **NOT_A_FINDING**; DOM variant **NEEDS_VALIDATION** | file + session-transcript |
| F-10 | FTP directory listing | **CONFIRMED** | session-transcript |
| F-11 | Backup download via null byte | **CONFIRMED as access-control bypass**; content sensitivity **NOT ESTABLISHED** | file (403 leg) + session-transcript (200 leg) + tracker |
| F-12 | Admin config without auth | **CONFIRMED** | file |
| F-13 | Verbose error handling | **CONFIRMED** | file + tracker |
| F-14 | Missing headers | **CONFIRMED as hardening observation** (CSP, Referrer-Policy only; HSTS removed) | file |

## Still requiring validation (nothing here was upgraded to fill these gaps)
1. **F-08 execution** — the stored payload's execution in a victim browser. Needs a
   browser that can reach the lab's localhost; none is available to the agent.
2. **F-09 DOM variant** — the frontend DOM sink for track-order/search. Same blocker.
3. **F-06 beyond 20 attempts** — whether any lockout/threshold exists at higher
   counts. Would require new active testing (not performed; needs its own approval).
4. **F-11 content sensitivity** — would require reading the downloaded file into
   evidence; deliberately not done in this audit phase.
5. **File-grade evidence for the session-transcript items** (F-07, F-08, F-10, and
   the 200 leg of F-11, plus the final 5-solve tracker state): if an independent
   re-check from files is ever required, these must be re-captured with a proxy or
   saved outputs — a new, separately approved action, not part of this finalization.

## What was NOT done in Phase 3.1
No new requests were sent to the lab. The lab was not modified or restarted. No tool
was installed. No other skill was changed. No evidence limitation was removed or
softened; the four corrections above narrow earlier claims, and none widens one.
Phase 4 has not been started and awaits separate approval.
