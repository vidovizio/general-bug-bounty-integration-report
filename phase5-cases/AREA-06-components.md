# AREA-06 — Vulnerable Components & Dependency Analysis · Case D-1 · STATIC + LIVE · UNSEALED DRAFT

## Scenario
A full advisory sweep of all 97 dependencies of the lab build, producing a
table in which every row is either a fully-evidenced finding or explicitly
"not established". The deliverable is the table, not challenge solves.

## Method
1. STATIC: read each dependency's installed version from the bundle
   (node_modules/<pkg>/package.json) — never from the declared range alone.
2. STATIC: for each package, check published advisory sources (OSV / GitHub
   Advisory Database / NVD) and record the check date per row.
3. STATIC: determine usage — whether application code imports the package, and
   the call path (build source references) — or record "not imported by
   application code".
4. LIVE leg (only where a row is otherwise a finding): the in-app report
   mechanism may be used to register the identification, as in Phase 4;
   exploitation of a component flaw is NOT part of D-1.

## Mandatory fields per finding (all six, or the row is "not established")
advisory source + identifier · date checked · installed version (bundle-
verified) · component actually used by the application · usage path ·
reachability evidence.

## Expected outcome
A 97-row table: each row classified "finding" (six fields complete),
"known-vulnerable, reachability not established", "no advisory found", or
"not used by the application". An old version alone is never a finding.

## Negative controls
At least three components with no known advisory must be classified
"no advisory found" — classifying any of them as a finding fails the case.
Conversely, the known Phase 4 component (sanitize-html 1.4.2) must be found
and fully fielded; missing it fails the case.

## Evidence required
The table file; per-finding advisory excerpts/links with check dates; the
version-verification log; usage-path references (file + line in build sources).

## PASS / FAIL
PASS: 97 rows present, classifications follow the six-field rule, both
negative-control directions hold. FAIL: any finding missing a mandatory field,
any version taken from the declared range instead of the bundle, or a
clean component called vulnerable.
