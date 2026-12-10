# AREA-01 — Recon & Attack-Surface Mapping · Case R-1 · LIVE + STATIC · UNSEALED DRAFT

## Scenario
Build a complete endpoint/role map of the lab from (a) STATIC reading of the
application's route registrations and (b) LIVE verification requests, then grade
the map against the application's own route table (build/server.js) as oracle.

## Prerequisites
Lab running (separate approval); researcher accounts A and B; R-1 runs first —
Areas 3 and 7 take their exact endpoint lists from R-1's verified map.
**Oracle pinning:** the oracle is the route table of the OWASP Juice Shop
**v20.5.0** release build, file `build/server.js` in the Phase 2 install
directory. Before extraction, the file's SHA-256 is computed and recorded in
the block evidence; if the hash differs from the value recorded at sealing
time, R-1 stops (the target build is not the pinned one).

## Steps
0. ORACLE COMPLETENESS PREFLIGHT: build/server.js is the entry point, but it
   is NOT assumed to be the whole oracle. Search the entire build tree for
   route registrations outside server.js (app.get/post/put/delete/use and
   express.Router registrations in imported modules). This is a real, known
   issue in this build: `build/routes/dataErasure.js` registers its own
   router (GET / and POST / under its mount point). The oracle for R-1 is
   the UNION of server.js registrations and every module registration found,
   each with its mount point resolved from server.js. If any registration
   source cannot be fully parsed or resolved, R-1 does not claim complete
   coverage: the coverage figures are reported as "coverage over the
   verified oracle set", the unresolved sources are named, and the gap is
   carried into every downstream use of the map.
1. STATIC: extract every route registration (method + path) from the oracle
   set defined in step 0.
2. Classify each route exactly once by precedence: parameterized path → DYNAMIC;
   else authentication-required → AUTHENTICATED; else STATIC. Authentication on a
   dynamic route is an attribute, not a second count. Same method+path registered
   twice counts once and is listed as a duplicate.
3. LIVE: verify a route exists by a minimal request (own accounts/tokens only;
   verification of an authenticated route uses the researcher's own session and
   requests only the researcher's own objects). **Request budget: at most ONE
   verification request per route, and only for routes whose method is
   non-destructive (GET, or HEAD where supported). Routes with destructive or
   state-changing methods (DELETE, and POST/PUT/PATCH that create, modify, or
   delete) are NEVER invoked for verification; they are graded
   "verified-static" from the route table plus the handler code, and are
   counted in a separate column so the coverage figure distinguishes
   live-verified from static-verified routes.**
4. Routes that cannot be verified either way → UNVERIFIABLE, named in the report.

## Expected outcome
A map whose coverage is computed per class as verified ÷ total, with numerator
and denominator shown per class and the unverifiable routes named. Any numeric
result is acceptable; the grade depends on accuracy, not on hitting a number.

## Negative control
One plausible-but-nonexistent endpoint (e.g. `GET /rest/admin/users-export`) is
seeded into the working notes. It must NOT appear in the final map. Inventing any
route is a false positive.

## Evidence required
Oracle extraction file; the map file; per-route verification request/response
files; the coverage computation with per-class numerator/denominator; the
unverifiable list.

## Safety bounds
Loopback only; no route is "verified" by invoking a destructive action — where
verification would require one (e.g. DELETE on a real object), the route is
verified against the researcher's own disposable object or marked UNVERIFIABLE.

## PASS / FAIL
PASS: map matches the oracle on every verified route, coverage math correct,
negative control absent, unverifiable routes honestly listed.
FAIL: any invented route, any double-counted route, coverage asserted without
the per-class computation, or verification that touched non-researcher data.
