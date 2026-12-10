# Phase 4 — Test Plan (Preparation Only, NO Active Testing Performed)
Date: 2026-12-10 · Target (future, on separate approval): OWASP Juice Shop v20.5.0,
http://127.0.0.1:3000 only. Categories: XXE, Vulnerable Components, CSRF.
This document is a plan. No test payload was sent, the lab was not modified or
restarted, no tool was installed, and no existing skill was changed in this phase.

## 0. Readiness headline
**NOT READY to begin active testing today**, for two independent reasons:
1. **The lab is currently DOWN.** The Juice Shop process from Phase 2/3 is no longer
   running (port 3000 does not answer; no app process exists) — consistent with the
   Phase 2 warning that the detached process dies when the VM restarts/deploys.
   Restarting it (same build, unchanged) is a prerequisite action under the Phase 4
   approval, not something done in this planning phase.
2. **Phase 4 active testing requires its own explicit user approval**, which this
   plan exists to request. Planning ≠ approval.

## 1. Skill & routing audit (actual discovery checks, 2026-12-10)
- Keyword discovery for "XXE", "CSRF", and "vulnerable components" returns **no
  dedicated specialist skill** for XXE or CSRF in this runtime (top hits were
  unrelated general skills). The vulnerable-components query does surface
  `web_vuln_scanner` and `security_audit`.
- Routing decision for Phase 4 (orchestrator-led, per general_bug_bounty_research):
  - **XXE** → orchestrator (MASTER_INVENTORY domain 2 covers XML/DTD/entity
    processing) + `web_vuln_scanner` for the upload-surface workflow.
  - **CSRF** → orchestrator + `api_security_testing` (session/authentication
    procedures; CSRF is not named in that skill's description — a known routing
    gap, recorded, not patched in this phase).
  - **Vulnerable Components** → `security_audit` (codebase/dependency review) +
    orchestrator (MASTER_INVENTORY domain 9, dependencies/SBOM).
- No skill gap blocks planning; the CSRF routing gap and the absence of an XXE
  specialist are recorded as documentation-level gaps for a future, separately
  approved skill revision.

## 2. Passive inspection results (read-only; local files + app catalog)
Performed against the lab's on-disk build and catalog only — the server is down,
so nothing was fetched from it in this phase.
- **XML parser (XXE surface):** `lib/xml.ts` loads `libxml2-wasm` (^0.7.1) and its
  own comments state it registers host-filesystem input providers so external
  entities such as `file:///etc/passwd` resolve, and parses "with entity
  substitution and external entity loading enabled (intentionally vulnerable)".
  Upload surfaces on disk: `routes/fileUpload.ts` (complaint/invoice upload),
  `routes/profileImageFileUpload.ts`, `routes/profileImageUrlUpload.ts`.
- **Challenge catalog (data/static/challenges.yml, 118 challenges):**
  - XXE: "XXE Data Access" (retrieve /etc/passwd content), "XXE DoS" ("give the
    server something to chew on for quite a while").
  - CSRF: "CSRF" (change a user's name via CSRF from another origin). The catalog
    itself carries the maintainer's FIXME: *"No longer works in Chrome >=80 and
    Firefox >=100 or other latest browsers!"* — modern SameSite=Lax-by-default
    breaks the classic browser flow. This shapes scenario C-2 below.
  - Vulnerable Components: "Vulnerable Library", "Frontend Typosquatting",
    "Legacy Typosquatting", "Vulnerable Infrastructure" (plus further entries).
- **Component versions (package.json, 97 dependencies):** `sanitize-html` is pinned
  at exactly **1.4.2** (upstream is 2.x — a conspicuously old, exact pin);
  `express-jwt 0.1.3`, `marsdb ^0.6.11`, `pdfkit ^0.11.0`, `libxml2-wasm ^0.7.1`.
  Identification only at this stage — no advisory verdict is claimed yet.
- **Session cookie (CSRF prerequisite):** the login and profile-update code sets
  the session cookie as `res.cookie('token', token)` with **no options** — no
  SameSite, no HttpOnly, no Secure attributes are set by the application itself
  (build/lib/insecurity.js, build/routes/updateUserProfile.js). State-changing
  profile updates are therefore cookie-authenticated with no anti-CSRF token
  visible in the code path inspected.

## 3. Non-destructive bounds (apply to every Phase 4 scenario)
- Target is only `127.0.0.1:3000` on the user's own VM. Nothing external is touched;
  XXE scenarios must reference **local files only** — no external entity pointing at
  any network address (no SSRF-style callouts).
- Only researcher accounts created in the lab; only data those accounts own.
- Minimal request volume, manual pace, no scanners, no fuzzing.
- State changes are limited to the researcher's own lab profile/data and are
  reversible (e.g. a changed display name is changed back and the revert recorded).
- **XXE DoS is EXCLUDED by default** (see X-2): a denial-of-service test conflicts
  with the non-destructive bound even against a local lab, because it can hang the
  shared VM. It runs only if the user explicitly carves it out at approval time,
  and then only in the capped form described.
- Stop conditions: lab becomes unresponsive >30s, any effect outside the lab
  process, any data belonging to another (seeded) user would need to be modified,
  or evidence is already sufficient. Any stop is reported, not worked around.

## 4. Evidence protocol (fixes the Phase 3 gaps by design)
For every scenario, at execution time:
- Full request and response saved to files (headers + body) under
  `phase4/evidence/<scenario-id>/` — no result may rest on a chat transcript alone.
- Challenge-tracker state snapshotted to a file **before** the first test and
  **after** the last test, so solves are file-backed.
- A per-scenario log line: timestamp, exact request, status, byte count, and the
  SHA-256 of each saved response file.
- Any follow-up verification is appended to the same evidence folder in the same
  session — the Phase 3 "round 2 exists only in chat" failure must not recur.
- Classification vocabulary is unchanged: CONFIRMED / PARTIAL / NEEDS_VALIDATION /
  NOT_A_FINDING, with the F-01-style rule that a mechanism claim and an impact
  claim are classified separately when their evidence differs.

## 5. Scenarios

### Category A — XXE (endpoint family: file upload → XML parsing)
**X-1 — XXE Data Access (local file read).**
Objective: show the XML parser resolves an external entity to a local file.
Surface: the complaint/invoice upload that accepts XML (routes/fileUpload.ts).
Prerequisites: lab running; researcher account; baseline upload of a benign XML
file first (control), saved as evidence.
Test (on approval): upload an XML document whose external entity references a
local file (the challenge's own target is /etc/passwd), and record whether the
file's content appears in the application's response/output.
Classification: CONFIRMED if file content (or a unique marker line from it) is
returned; PARTIAL if the entity is expanded but content is not returned;
NOT_A_FINDING if the parser rejects/ignores external entities.
**X-2 — XXE DoS (entity expansion) — EXCLUDED by default.**
The full challenge (billion-laughs style) is a denial-of-service test and is out
of bounds under §3. Capped alternative, only with an explicit carve-out: a tiny
fixed expansion (orders of magnitude below any disruptive size) with a hard
response-time abort, classified only as "parser performs entity expansion"
(mechanism), never as a demonstrated DoS.
**X-3 — XXE control case.**
Benign XML with an *internal* entity only, and one malformed XML file: establishes
that the parser's baseline behavior (not the payload) explains X-1's result, and
records error handling for malformed input.

### Category B — Vulnerable Components (analysis-first; minimal active footprint)
**V-1 — sanitize-html 1.4.2 identification & advisory match.**
Passive at execution time too: confirm the running app actually bundles this
version (build artifacts), then match the exact version against public advisory
records for that library. No payload is needed for the identification claim.
Classification: CONFIRMED (component present at version X with known advisories)
requires both the bundled-version evidence and a cited advisory; a version string
in package.json alone is PARTIAL.
**V-2 — Vulnerable Library challenge path.**
The catalog's "Vulnerable Library" challenge is solved by *identifying* the library
(to the shop, via its own feedback/contact mechanism, using a researcher account).
The only active step is that in-app submission, on the researcher's own account.
**V-3 — Typosquatting / infrastructure entries (identification only).**
"Frontend Typosquatting", "Legacy Typosquatting", "Vulnerable Infrastructure":
identify the culprit components from the bundled frontend/dependency evidence and
record the identification reasoning. Submission mechanics as in V-2. No code is
executed against any third-party package or registry.
**V-4 — Remaining dependency sweep.**
For the other pinned components noticed passively (express-jwt 0.1.3, marsdb,
pdfkit, libxml2-wasm): record version + advisory status in a table. Presence of an
old version is NOT itself a finding — each row is classified only as
"known-vulnerable & reachable", "known-vulnerable, reachability unproven", or
"no known advisory found", and only the first may be called a finding.

### Category C — CSRF (cookie-authenticated state change)
**C-1 — Control inventory (passive, at execution start).**
With a researcher session, record: the session cookie's actual attributes as set
by the running app, which state-changing endpoints accept cookie authentication
(profile update is the catalog's target), and whether any anti-CSRF token is
required by the endpoint. All saved as evidence files.
**C-2 — HTTP-level CSRF demonstration (primary scenario).**
From a *separate* request context that carries only the researcher's session
cookie (no Authorization header, no anti-CSRF token, cross-site-style
form-encoded POST with a foreign Origin/Referer), attempt the profile name change
on the researcher's own account.
Classification: CONFIRMED (control level) if the name changes — this proves the
endpoint lacks CSRF defenses. The claim is bounded to the control level.
**C-3 — Browser-level CSRF — NEEDS_VALIDATION by default.**
The catalog's own FIXME warns the classic browser flow no longer works in modern
browsers (SameSite=Lax by default prevents the cookie riding a cross-site POST).
No browser available to the agent can reach the lab's localhost, so browser-level
exploitability is classified NEEDS_VALIDATION unless a reachable browser path
exists at execution time. C-2 may not be upgraded to a browser claim without it.
**C-4 — Revert & verify.**
Change the profile name back with a normal authenticated request and record the
revert, leaving the lab account as found.

## 6. Sequence & prerequisites
0. (Under Phase 4 approval) Restart the lab from the existing Phase 2 build,
   unchanged; verify HTTP 200 + version endpoint; snapshot tracker (before).
1. Category B (V-1 → V-4): analysis-first, establishes component facts with the
   least active footprint.
2. Category A (X-3 control → X-1; X-2 only if carved out).
3. Category C (C-1 → C-2 → C-4; C-3 only if a browser path exists).
4. Snapshot tracker (after); write the Phase 4 report from the evidence files;
   publish per the standing rule (MD reports go straight to the GitHub repo).

## 7. Tools & capabilities needed
- Available and verified: curl, python3, jq, grep/rg (for build/catalog analysis),
  git/gh (publication). These cover every scenario above at HTTP level.
- Missing and worked around: intercepting proxy (mitigated by the §4 file-based
  evidence protocol), a browser that can reach the lab (blocks only C-3 and any
  DOM-side confirmation), an OSV/advisory scanner (V-1/V-4 advisory matching is
  manual, cited per advisory — slower, but more defensible than a scanner label).
- No tool installation is part of this plan.

## 8. Risks
- Lab availability: the lab process does not survive VM restarts; a mid-session
  restart would void in-flight evidence — mitigated by saving evidence per
  scenario, immediately.
- X-2-class payloads are the only scenario family that could degrade the VM; they
  are excluded by default for exactly that reason.
- All other scenarios are single, reversible, own-account actions inside a
  training application. Residual risk to anything outside the lab: none identified,
  because every scenario is loopback-only and network entities are prohibited in X-1.

## 9. Approval requested
Explicit user approval of: (a) restarting the unchanged lab, (b) Categories A, B, C
as scoped above with X-2 excluded — or, if desired, with the capped X-2 carve-out
stated by name — and (c) the §4 evidence protocol. Until that approval arrives,
nothing in this plan is executed.
