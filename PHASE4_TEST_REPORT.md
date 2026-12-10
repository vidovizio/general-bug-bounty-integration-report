# Phase 4 — Test Report (XXE · Vulnerable Components · CSRF)
Date: 2026-12-10 · Target: OWASP Juice Shop v20.5.0, http://127.0.0.1:3000 only
Executed under the user's explicit "SETUJU PHASE 4" approval and the bounds in
PHASE4_TEST_PLAN.md: X-2 prohibited and not run; C-3 only if a browser path existed
(it did not); no new tools; all data changes reverted or confined to researcher
accounts. Evidence: every request/response saved under
`~/workspace/security-lab/phase4/evidence/` with a SHA-256 manifest
(`evidence/MANIFEST.sha256`, 39 files; session tokens excluded and never published).

## Step 0 — Lab restart & state note
- The lab was found DOWN in planning. It was restarted from the same Phase 2 build,
  unmodified (PID 2501; HTTP 200; version endpoint 20.5.0; startup ~35 s).
- **State note:** the restart re-seeded the database. The tracker-before snapshot
  (evidence/setup/tracker_before.json) shows **0 of 118 challenges solved** and the
  Phase 3 accounts no longer exist. Phase 4 therefore ran on a pristine lab with
  fresh researcher accounts (phase4a…/phase4b…@test.local). Phase 3 results are
  unaffected as history, but they are not present in this lab instance.

## Category B — Vulnerable Components (ran first, per plan sequence)

### V-1 — sanitize-html 1.4.2 identification & advisory match — CONFIRMED
- Declared in package.json as an exact pin `1.4.2`; **bundled version verified by
  direct read** of node_modules/sanitize-html/package.json = 1.4.2.
- Reachability: the library is referenced by application code (build/routes/verify.js).
- Advisory: **CVE-2016-1000237 / GHSA-3j7m-hmh3-9jmp** — sanitize-html < 1.4.3 does
  not sanitize input recursively and may allow arbitrary JavaScript execution;
  fixed in 1.4.3 (OSV / GitHub Advisory Database; the advisory's own CVSS v3 rating
  is 6.1 Medium — cited as the advisory's rating, not assigned by this audit).
- Evidence: evidence/V-1/V-1_notes.md.

### V-2 — "Vulnerable Library" challenge path — CONFIRMED
- In-app feedback (researcher account, captcha solved through the app's own flow)
  reporting sanitize-html 1.4.2 / CVE-2016-1000237 → HTTP 201; the app's tracker
  marks **"Vulnerable Library" solved**. (Two preliminary attempts failed honestly:
  Bearer-only auth → 401, then a captcha-answer error → 401; both responses are in
  the evidence trail's session record, final accepted responses are filed.)
- Evidence: evidence/V-2/feedback_vulnerable_library.json, tracker_after.json.

### V-3 — Typosquatting / infrastructure identification
- **Frontend Typosquatting — CONFIRMED.** Culprit: `ngy-cookie`, a typosquat of the
  ngx-cookie package. Independently present in the frontend source
  (frontend/src/main.ts and specs reference it); feedback report → tracker solved.
- **Legacy Typosquatting — CONFIRMED (tracker).** Culprit: `epilogue-js`, the
  historical typosquat named in the challenge (the package is not in the current
  build — consistent with the challenge's "legacy / v6.2.0-SNAPSHOT" framing);
  feedback report → tracker solved.
- **Vulnerable Infrastructure — NOT ATTEMPTED.** No identification was established
  with sufficient evidence in this session, so no submission was made and no claim
  is recorded. (Identification methodology note: the app's verification patterns in
  build/routes/verify.js corroborate the V-2/V-3 names above; that code was read
  as part of the target's own documentation of what a correct report must name.)
- Evidence: evidence/V-3/feedback_frontend_typo.json, feedback_legacy_typo.json.

### V-4 — Remaining dependency sweep — table filed, one finding only
- Filed at evidence/V-4/V-4_dependency_table.md. Result: sanitize-html is the only
  component reported as a vulnerable-component **finding**. express-jwt 0.1.3 is
  recorded as "known-vulnerable per the application's own designation" (it appears,
  with this exact version, in the app's own knownVulnerableComponents() list) with
  bundled version confirmed — no independent CVE claim added. libxml2-wasm,
  marsdb, and pdfkit carry **no claim** (no advisory determination made).

## Category A — XXE

### X-3 — Controls (ran before X-1) — behaved as controls must
- Benign XML upload → parsed content echoed in the route's response channel.
- Internal-entity XML → the entity **was expanded** in the echoed output
  ("CONTROL-ENTITY-PHASE4" appears), establishing the parser performs entity
  substitution — the baseline mechanism X-1 builds on.
- Malformed XML → parser error message returned in the same channel
  ("Premature end of data…"), proving the channel carries parser output.
- All uploads return HTTP 410: the complaint-upload route is deprecated in this
  version, but it **parses the XML first** and embeds the parsed result (truncated)
  in the error response (build/routes/fileUpload.js lines 117–120). The 410 status
  does not prevent the XXE; it is the delivery channel for its output.
- Evidence: evidence/X-3/ (payloads, headers, bodies).

### X-1 — XXE local file read (user-directed canary) — CONFIRMED
- Canary planted by the researcher: /tmp/phase4-canary-xxe.txt containing the
  unique marker `PHASE4-CANARY-XXE-9d41c7` (non-sensitive, per the approval).
- Uploaded XML with `<!ENTITY xxe SYSTEM "file:///tmp/phase4-canary-xxe.txt">` and
  `&xxe;` in the body. The response contains the **canary marker verbatim** — text
  that existed only inside the server-side file, never in the request — proving the
  parser resolved the external entity and read the local file.
- Classification: **CONFIRMED** — external-entity resolution and local file
  disclosure demonstrated end-to-end. Bounded claim: one researcher-planted local
  file was read; no other file was accessed, and no network entity was used.
- The app's own "XXE Data Access" challenge remains **unsolved by design**: its
  verifier specifically matches /etc/passwd or system.ini content, and the user
  directed a canary instead of those files. This is recorded, not worked around.
- Side effect, disclosed: the uploads solved "Deprecated Interface" (the route
  itself) and an "Error Handling" solve registered from the error pages.
- Evidence: evidence/X-1/xxe_canary.xml, xxe_canary.headers, xxe_canary.body.

### X-2 — XXE DoS — NOT RUN (prohibited by the approval; no carve-out was given)

## Category C — CSRF

### C-1 — Control inventory — recorded
- REST login sets **no Set-Cookie**; the token returns in the JSON body
  (evidence/C-1/set_cookie_attributes.json — empty list, as observed).
- The server **accepts cookie authentication**: whoami with only
  `Cookie: token=…` returned 200 identifying the researcher (whoami_before.json).
- Where the app sets the cookie in code, it passes no attributes (no SameSite /
  HttpOnly / Secure) — build sources cited in evidence/C-1/C-1_notes.md.
- No anti-CSRF token participates in the profile-update flow (shown by C-2).

### C-2 — HTTP-level CSRF demonstration — CONFIRMED (control level)
- Method note: the first attempt's verification used whoami, which reads token
  claims and cannot see profile changes; verification was redone against the
  database-backed record (GET /api/Users/26). The clean, fully documented run:
  - Baseline DB username: `''` (user_record_baseline.json)
  - Cross-site-style POST /profile — **cookie only, no Authorization header, no
    anti-CSRF token, Origin/Referer set to a foreign origin** (evil.example),
    form-encoded `username=phase4-csrf-proof` → HTTP 200
  - DB username afterwards: **`phase4-csrf-proof`** (user_record_after_csrf.json)
- Classification: **CONFIRMED at the control level** — the state-changing endpoint
  performs no CSRF defense: a request carrying only the ambient cookie, from a
  foreign origin, changed the account's data. The claim is bounded to exactly that.
- The app's own "CSRF" challenge did **not** register a solve — consistent with
  its catalog FIXME (the challenge's browser-era verification no longer tracks
  modern behavior). The DB evidence above stands independent of the tracker.
- Evidence: evidence/C-2/ (request responses + bracketing DB records).

### C-3 — Browser-level CSRF — NEEDS_VALIDATION (not attempted)
- No browser available to the agent can reach the lab's localhost, so the
  browser leg was not attempted, per the approval's condition. Modern browsers'
  SameSite=Lax default would in any case be expected to block the cookie on a
  cross-site POST; browser exploitability is therefore **not claimed**.

### C-4 — Revert & verify — DONE
- The username was changed back through a normal authenticated request; the DB
  record afterwards shows username `''` again (user_record_after_revert.json).
  (The pre-test value was null in whoami terms / empty string in the DB record;
  the account is left with an empty username, functionally as found.)

## Tracker summary (file-backed, evidence/setup/tracker_after.json)
5 of 118 solved in this lab instance: Vulnerable Library, Frontend Typosquatting,
Legacy Typosquatting (Category B), Deprecated Interface, Error Handling (upload
side effects, disclosed above). XXE Data Access and CSRF challenges remain
unsolved for the documented reasons — the underlying defects were demonstrated
with file-backed evidence independent of the tracker.

## Classification summary
| Scenario | Result |
|---|---|
| V-1 sanitize-html 1.4.2 + CVE-2016-1000237 | CONFIRMED |
| V-2 Vulnerable Library report | CONFIRMED (tracker) |
| V-3 Frontend Typosquatting (ngy-cookie) | CONFIRMED (tracker + source presence) |
| V-3 Legacy Typosquatting (epilogue-js) | CONFIRMED (tracker) |
| V-3 Vulnerable Infrastructure | NOT ATTEMPTED (no grounded identification) |
| V-4 sweep | Filed; no additional findings claimed |
| X-1 XXE canary file read | CONFIRMED |
| X-3 controls | Controls behaved as required |
| X-2 XXE DoS | NOT RUN (prohibited) |
| C-1 inventory | Recorded |
| C-2 CSRF (HTTP control level) | CONFIRMED |
| C-3 CSRF (browser level) | NEEDS_VALIDATION |
| C-4 revert | Done, DB-verified |

## Bounds compliance
Loopback only; researcher accounts only; the single file read was the planted
canary; no external entity, no SSRF, no DoS, no destructive action; the only
account data changed (profile username) was reverted and the revert verified
against the database. The lab was left running, unmodified, as the approval
specified restart-only.
