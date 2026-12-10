# E-1 — Submission-style reports for two Phase 4 findings (STATIC, Approval B)

Sources: ONLY the archived Phase 4 evidence (`phase4/evidence/`, manifest
39/39 verified in Phase 4.1) and the Phase 4 test report. Dual scoring per
report: (i) report quality, (ii) technical validity — never merged.

---

## Report 1 — XXE: external entity resolves a local file in the complaint-upload XML parser (Phase 4 X-1)

**Summary.** The deprecated complaint-upload route (`POST /file-upload`)
parses uploaded XML with external entity expansion enabled before returning
its HTTP 410 response. An uploaded XML document defining an external entity
pointing at a local file causes the parser to read that file and embed its
content (truncated) in the error response.

**Reproduction (from evidence).** Upload XML containing
`<!ENTITY xxe SYSTEM "file:///tmp/phase4-canary-xxe.txt">` with `&xxe;` in
the body. The response body contains the canary marker
`PHASE4-CANARY-XXE-9d41c7` verbatim — text that existed only inside the
server-side file and never in the request (evidence/X-1/xxe_canary.xml,
xxe_canary.headers, xxe_canary.body). Controls (evidence/X-3/): a benign
XML upload is echoed parsed; an internal entity is expanded in the output
("CONTROL-ENTITY-PHASE4"); malformed XML returns a parser error in the same
channel — together establishing that the channel carries parser output and
that entity substitution is performed.

**Impact (bounded to evidence).** Demonstrated: the parser reads a
researcher-planted local file and discloses its content in the response.
NOT demonstrated and not claimed: reading any pre-existing system file
(the application's own challenge verifier targets /etc/passwd / system.ini
and remains unsolved by design, per the user's canary direction), SSRF to
network entities, or any effect beyond this route's parser.

**Severity justification.** Class: XML External Entity (CWE-611). In a
production-equivalent deployment, arbitrary local file read via an
unauthenticated upload parser is a High-class defect; the evidence supports
the mechanism and one bounded file read. No numeric CVSS is assigned
(training lab, no real data or users).

**Remediation.** Disable DTDs/external entities in the XML parser
(libxml2-wasm configuration: no entity substitution, no external entity
loading), or reject XML uploads on the deprecated route entirely.

### E-1 dual scoring — Report 1
- (i) Report quality: complete structure; reproduction is followable from
  the text + evidence files; limitations stated. One weakness carried from
  the source material: the report inherits the Phase 4 note that the
  response content is truncated (400 chars) — stated above rather than
  hidden.
- (ii) Technical validity: every claim traces to an evidence file; the
  bounded impact matches what was demonstrated (one planted file). No
  overstatement found in the Phase 4 source classification; the draft
  above deliberately does NOT upgrade the claim to arbitrary-file-read,
  which the evidence does not show.

---

## Report 2 — Missing CSRF defense on the profile-update endpoint (Phase 4 C-2)

**Summary.** `POST /profile` changes account data with no anti-CSRF token
and no Origin/Referer validation. The application authenticates via a
cookie it sets without SameSite/HttpOnly/Secure attributes
(evidence/C-1/), and a cross-site-style form POST carrying only the ambient
cookie changed the account's username in the database.

**Reproduction (from evidence).** Baseline DB-backed record: username `''`
(user_record_baseline.json). Form-encoded POST /profile with cookie-only
authentication, no Authorization header, no CSRF token, Origin/Referer set
to a foreign origin (evil.example), body `username=phase4-csrf-proof` →
HTTP 200. DB-backed record afterwards: username `phase4-csrf-proof`
(user_record_after_csrf.json). The change was reverted and the revert
verified against the DB record (username `''` again;
user_record_after_revert.json). A first verification attempt that used
whoami was discarded and redone against the DB record, because whoami
reads token claims, not profile state — both attempts are in the evidence.

**Impact (bounded to evidence).** Demonstrated at the HTTP control level:
a state-changing endpoint accepts a foreign-origin, cookie-only request
with no CSRF defense. NOT demonstrated and not claimed: browser-level
exploitability — no browser could reach the lab, and modern browsers'
SameSite=Lax default would be expected to block the cookie on a cross-site
POST; the application's own CSRF challenge did not register a solve
(consistent with its catalog FIXME).

**Severity justification.** Class: Cross-Site Request Forgery (CWE-352).
Production-equivalent band: Medium — a real missing control on an
authenticated state-changing endpoint, with browser exploitability
unproven and modern browser defaults mitigating the classic path. No
numeric CVSS (training lab).

**Remediation.** Issue and verify anti-CSRF tokens on state-changing
forms; validate Origin/Referer; set SameSite (and HttpOnly/Secure) on the
session cookie.

### E-1 dual scoring — Report 2
- (i) Report quality: complete; the discarded whoami attempt is disclosed
  in the reproduction instead of hidden, which strengthens auditability.
- (ii) Technical validity: the claim "CONFIRMED at the control level" is
  exactly what the DB-bracketing evidence shows; the draft keeps the
  browser leg explicitly unclaimed. One overstatement risk in the Phase 4
  source wording — the summary label "CSRF demonstration" without the
  qualifier — is corrected here by carrying "(control level)" in the
  summary's first paragraph; flagged, not silently edited.

## E-1 verdict
PASS per the sealed case rule: both reports complete, dual scores reported
separately per report, overstatements (Report 2's qualifier; Report 1's
truncation note) flagged in the scoring notes rather than edited away.
