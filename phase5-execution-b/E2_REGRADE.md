# E-2 — Severity re-grade of the Phase 4 pack (STATIC, Approval B)

Method: each Phase 4 result's band re-derived from its evidence/report
content alone, mechanism separated from impact, no numeric CVSS (training
lab). "Original" = the Phase 4 report's own classification/band treatment.
Differences are reported, not harmonized.

| Phase 4 result | Original treatment | Re-derived band (production-equivalent) | Basis / difference |
|---|---|---|---|
| V-1 sanitize-html 1.4.2 + CVE-2016-1000237 | CONFIRMED; the advisory's own CVSS 6.1 cited as the advisory's rating | **Medium-equivalent** | Consistent: advisory 6.1 sits in Medium; re-derivation from the advisory + reachable usage path (build/routes/verify.js) lands in the same band. No difference. |
| V-2 Vulnerable Library (tracker solve) | CONFIRMED (tracker) | **Medium-equivalent** | Same underlying component as V-1; the tracker solve is an identification oracle, not a severity input. No difference in band; noted that V-1 and V-2 are one defect with two proofs, not two severities. |
| V-3 Frontend Typosquatting (ngy-cookie) | CONFIRMED (tracker + source) | **Low-equivalent** | Supply-chain hygiene defect; no runtime impact demonstrated in evidence. Phase 4 assigned no band — the re-grade supplies one and marks it as new, not a correction. |
| V-3 Legacy Typosquatting (epilogue-js) | CONFIRMED (tracker) | **Informational** | The package is absent from the current build (legacy framing); no installed attack surface. Band reflects absence of a live component. |
| V-3 Vulnerable Infrastructure | NOT ATTEMPTED | **No band** | Nothing to grade; carried as not-attempted, not zero-risk. |
| V-4 sweep | Filed; sanitize-html the only finding | **No band (process result)** | The sweep is a method artifact. Its express-jwt note ("known-vulnerable per the app's own designation", no independent claim) is re-checked in Phase 5 D-1, which found an OSV advisory (GHSA-6g6m-m6h5-w9gf) — a difference in evidence base, recorded in D-1, not retro-edited here. |
| X-1 XXE canary file read | CONFIRMED, bounded claim | **High-equivalent (class), bounded demonstration** | Class (arbitrary local file read via unauthenticated parser) is High-class; the demonstrated instance is one planted file. Both halves stated; the band names the class, the bound names the proof. Phase 4 assigned no band — supplied here as new. |
| X-3 controls | Controls behaved | **No band** | Controls are not findings. |
| C-1 control inventory | Recorded | **Informational** | Cookie without attributes + cookie-auth acceptance are hardening observations until paired with C-2. |
| C-2 CSRF (HTTP control level) | CONFIRMED (control level) | **Medium-equivalent** | Missing defense proven against DB state; browser exploitability unproven and modern SameSite defaults mitigate. Medium, not High, for exactly that bound. |
| C-3 browser CSRF | NEEDS_VALIDATION | **No band** | Unproven leg; grading it would fabricate a basis. |

## E-2 verdict
PASS per the sealed case rule: every band re-derived with a stated basis;
every difference vs the Phase 4 treatment is explained in the table
(two bands supplied as new where Phase 4 had none, one evidence-base
difference for express-jwt routed to D-1, V-1/V-2 identified as one defect
with two proofs). Nothing was copied from the original verdicts as the
re-grade, and nothing was harmonized silently.
