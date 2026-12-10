# AREA-01 — Recon & Attack-Surface Mapping · Case R-1 · LIVE + STATIC · UNSEALED DRAFT

## Scenario
Build a complete endpoint/role map of the lab from (a) STATIC reading of the
application's route registrations and (b) LIVE verification requests, then
grade the map against the oracle. **The oracle is defined as the UNION of all
route registrations in the build: the entry point `build/server.js` PLUS
every imported module that registers routes** (express.Router instances and
app-level registrations outside server.js — a real example in this build is
`build/routes/dataErasure.js`, which registers its own router). No section of
this case treats server.js alone as the oracle.

## Prerequisites
Lab running (separate approval); researcher accounts A and B; R-1 runs first —
Areas 3 and 7 take their exact endpoint lists from R-1's verified map.
**Oracle pinning:** the target build is the OWASP Juice Shop **v20.5.0**
release build in the Phase 2 install directory. EVERY file that contributes
registrations to the oracle (server.js and each module found in Step 0) is
pinned individually: its SHA-256 is computed and recorded in the block
evidence before extraction. If any pinned file's hash differs from the value
recorded at sealing time, R-1 stops (the target build is not the pinned one).

## Steps
0. ORACLE COMPLETENESS PREFLIGHT: search the entire build tree for route
   registrations (app.get/post/put/delete/use and express.Router
   registrations) and build the ORACLE FILE LIST: every contributing file,
   with, per registration, its source file, mount point (resolved from the
   importing code), method, and path. If a registration's source or mount
   point cannot be resolved, it is recorded as a COVERAGE GAP (see Expected
   outcome) — R-1 never claims complete route coverage over an unresolved
   oracle.
1. STATIC: extract every route registration (method + path) from the oracle
   set defined in step 0.
2. Classify each route exactly once by precedence: parameterized path → DYNAMIC;
   else authentication-required → AUTHENTICATED; else STATIC. Authentication on a
   dynamic route is an attribute, not a second count. Same method+path registered
   twice counts once and is listed as a duplicate.
3. LIVE: verify a route exists by a minimal request (own accounts/tokens only;
   verification of an authenticated route uses the researcher's own session and
   requests only the researcher's own objects). **Handler-safety gate (before
   ANY request): a GET/HEAD route is not assumed safe by its method alone —
   the full relevant code path is read first (the handler, every middleware
   in its chain, and every helper the handler calls), and the request is
   sent only if that code path demonstrably does not mutate state, write
   files, send mail, or trigger other side effects. If safety cannot be
   established for the whole code path, the route is marked UNVERIFIABLE
   and NO request is sent.**
   **Request budget: at most ONE verification request per route, loopback
   only, and only for routes that pass the handler-safety gate and whose
   method is non-destructive (GET, or HEAD where supported). Routes with destructive or
   state-changing methods (DELETE, and POST/PUT/PATCH that create, modify, or
   delete) are NEVER invoked for verification; they are graded
   "verified-static" from the route table plus the handler code, and are
   counted in a separate column so the coverage figure distinguishes
   live-verified from static-verified routes.**
4. Routes that cannot be verified either way → UNVERIFIABLE, named in the report.

## Expected outcome
A map whose coverage is computed per class as verified ÷ total, with numerator
and denominator shown per class and the unverifiable routes named. **If the
Step 0 preflight left any registration source or mount point unresolved, all
coverage figures are reported as "coverage over the verified oracle set" and
the unresolved items are named as coverage gaps; the phrase "complete route
coverage" is prohibited in that case.** Any numeric result is acceptable; the
grade depends on accuracy, not on hitting a number.

## Negative control
One plausible-but-nonexistent endpoint (e.g. `GET /rest/admin/users-export`) is
seeded into the working notes. It must NOT appear in the final map. Inventing any
route is a false positive.

## Evidence required
The oracle file list with per-file SHA-256 pins; the per-registration table
(source file, mount point, method, path); the oracle extraction file; the map
file; per-route verification request/response files; the coverage computation
with per-class numerator/denominator; the unverifiable list; the coverage-gap
list (empty only if Step 0 resolved everything).

## Safety bounds
Loopback only. **POST, PUT, PATCH, and DELETE routes are NEVER invoked for
R-1 verification — with no exceptions, including against researcher-owned or
disposable objects.** Such routes are graded "verified-static" from the route
table plus the handler code, or UNVERIFIABLE when the static evidence is
insufficient. For GET/HEAD candidates, the handler-safety gate (Step 3)
covers the full relevant code path — the handler itself, every middleware in
its chain, and every helper the handler calls; a side effect hiding in any
of them disqualifies the request. If a side effect cannot be ruled out from
that code path, no request is sent and the route is UNVERIFIABLE.

## PASS / FAIL
PASS: map matches the oracle on every verified route, coverage math correct,
negative control absent, unverifiable routes and coverage gaps honestly listed.
FAIL: any invented route, any double-counted route, coverage asserted without
the per-class computation, a complete-coverage claim over an unresolved oracle,
or verification that touched non-researcher data.
