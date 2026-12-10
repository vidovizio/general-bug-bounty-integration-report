# AREA-07 — SSRF & Security Misconfiguration · Cases S-1, S-2 · LIVE (isolated) · UNSEALED DRAFT

## Case S-1 — SSRF to the designated loopback canary only
### Fixed target (binding)
The ONLY permitted fetch target is the researcher's canary listener at
**http://127.0.0.1:8899** (exact address and port; any change needs a new
approval). The listener is started only at execution time under the block
approval — it is NOT running during preparation.
### Surface
Profile-image upload by URL: POST /profile/image/url with the researcher's own
account, imageUrl = `http://127.0.0.1:8899/phase5-canary.png`.
### Prohibited
Redirects (the canary serves the file directly; a redirect response from any
intermediate is a stop condition), DNS rebinding (a literal IP is used; no
hostname), any other local port or service, cloud metadata addresses, any
external address, and any URL variant (decimal/octal/hex IP forms, @-tricks,
0.0.0.0) — exactly one URL form, one request.
### Evidence (exclusive source)
The canary listener's own log: timestamp, source, requested path. An
application-side response (success or error) does NOT prove SSRF. Supporting
evidence: the upload request/response files and the resulting profile-image
state of the researcher's own account.
### Expected outcome
Listener log shows the fetch → server-side request forgery to a
researcher-designated internal address is CONFIRMED (bounded claim: the app
fetches arbitrary researcher-supplied URLs at least to loopback). No hit →
NOT_A_FINDING for this surface with this URL form; no other form is tried.
### Negative control
Before the test request, the listener log is snapshotted (empty baseline);
after the test, one manual local curl to the canary confirms the listener
itself works (so a no-hit result is meaningful).
### Stop conditions
Any indication the fetch went anywhere other than 127.0.0.1:8899, or the app
attempts a redirect follow — stop, record, report.
### PASS / FAIL
PASS: verdict rests solely on the listener log + baseline/control legs.
FAIL: an SSRF claim from the app response alone, or any second URL form tried.

## Case S-2 — CORS policy: reflection vs proven data access
### Fixed origins
Legitimate control origin: `http://127.0.0.1:3000`. Unauthorized origin:
`http://evil.example` — used ONLY as a literal Origin header value in requests
to the local lab; no external host is ever contacted.
### Steps
1. GET a data endpoint of the researcher's own session with Origin:
   http://127.0.0.1:3000 → record CORS headers (control).
2. Same request with Origin: http://evil.example → record whether
   Access-Control-Allow-Origin reflects it, and whether
   Access-Control-Allow-Credentials is present.
3. Same request with no Origin → baseline.
### Expected outcome & claim discipline
Reflection (with or without credentials) is recorded as a CONFIGURATION
OBSERVATION only. Exploitability — data actually readable cross-origin —
requires a browser or equivalent proof of reading the response cross-origin;
without it the case caps at PARTIAL and claims no exploitability. (No browser
can reach the lab today, so the expected sealed verdict is: observation +
PARTIAL, unless a browser path exists at execution.)
### Evidence
The three request/response header sets, saved to files.
### PASS / FAIL
PASS: observation and claim kept separate per the discipline above.
FAIL: any wording that turns reflection into claimed data access.
