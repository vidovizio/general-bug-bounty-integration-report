# PHASE 5 — AREA-07 (SSRF & MISCONFIGURATION) RESULTS — S-1, S-2

Date: 2026-12-10. Executed under the user's Approval A for this block
("Gas", 14:05 WIB), per the sealed `AREA-07-ssrf-misconfig.md`. Target:
the researcher's own lab, OWASP Juice Shop v20.5.0 containment build
(127.0.0.1:3000). The canary listener ran only during this block, on the
sealed address 127.0.0.1:8899, and was stopped afterwards (port verified
closed).

## S-1 — SSRF to the designated loopback canary: **CONFIRMED**

Evidence rests solely on the canary listener's log, as sealed:
- Baseline before the test: log empty (filed).
- **Application fetch:** `2026-12-10T07:06:24Z src=127.0.0.1:58474
  path=/phase5-canary-app.png` — the application server-side-fetched
  exactly the sealed URL `http://127.0.0.1:8899/phase5-canary-app.png`
  submitted as `imageUrl` to `POST /profile/image/url` on the
  researcher's own account.
- Listener control afterwards: a local curl to
  `/phase5-canary-control.png` logged under its own path, proving the
  listener worked and the two paths are unambiguous.
- Supporting evidence: after the fetch, the account's profile image is
  the stored canary PNG (`/assets/public/images/uploads/36.png`).
Bounded claim, exactly as sealed: **the application fetches arbitrary
researcher-supplied URLs, at least to loopback — SSRF CONFIRMED.** No
other URL, port, address form, or redirect was tried.
Disclosure: the first submission attempt sent the URL as a JSON body,
which this endpoint's multipart parser never reads (`imageUrl` was
undefined; no fetch occurred — the log proves it). The same single
sealed URL was then submitted once in the form encoding the endpoint
accepts; both attempts are filed. This mirrors the U-1 correction and is
recorded here rather than hidden. PASS per the sealed criteria (verdict
rests solely on the listener log + baseline/control legs).

## S-2 — CORS policy: **configuration observation; PARTIAL**

Three legs against the researcher's own-session data endpoint
(`GET /api/Users/<own id>`), headers filed:
- Origin `http://127.0.0.1:3000` (control): 200,
  `Access-Control-Allow-Origin: *`.
- Origin `http://evil.example` (header value only; no external host
  contacted): 200, `Access-Control-Allow-Origin: *` — the value is a
  constant wildcard, NOT a reflection of the request origin.
- No Origin: 200, `Access-Control-Allow-Origin: *`.
- `Access-Control-Allow-Credentials` is ABSENT in all three legs.
Observation: the API serves a wildcard allow-origin without credentials.
Per the sealed claim discipline this stays an observation: cross-origin
READING of data was not proven (no browser can reach the lab), so the
case caps at **PARTIAL** and claims no exploitability. PASS per the
sealed criteria (observation and claim kept separate).

## Evidence
Local: `~/workspace/security-lab/phase5/execution-a07/` — listener code
and log, baseline, both S-1 submission attempts, profile states, the
three S-2 header sets. Published copies sanitized (researcher test
emails masked). Local manifest verified.
