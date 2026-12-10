# PHASE 5 — APPROVAL B RESULTS (STATIC/SIM only)

Executed 2026-12-10 under the user's Approval B. Bounds honored: **no
request to the lab or any target, no lab restart, no scanner, no listener,
no configuration or skill change.** Evidence: `phase5/execution-b/`
(SHA-256 manifest verified 7/7). Approval B is not Approval A, C, or J-4;
no live case was touched.

## Results per case

| Case | Mode | Result |
|---|---|---|
| D-1 | STATIC | **PASS** (static sweep). 97/97 rows filed (53 prod + 44 dev, tagged). 11 six-field static findings (advisory + bundle-verified version + require() usage path; exploitation not part of D-1 and not performed): compression 1.8.1, express-jwt 0.1.3 (OSV GHSA-6g6m-m6h5-w9gf — new evidence vs Phase 4's "no independent claim"), file-type 16.5.4, js-yaml 3.15.0, jsonwebtoken 0.4.0, marsdb 0.6.11, morgan 1.11.0, multer 2.4.0, notevil 1.3.3, sanitize-html 1.4.2, zod 4.4.3. hbs 4.2.1 = known-vulnerable, reachability not established. Negative controls hold both directions (43 rows no-advisory incl. clean samples; sanitize-html found fully fielded). 42 dev-side packages are NOT installed in the release bundle — recorded as declared-only, never version-guessed. The optional LIVE report leg was NOT run (needs Approval A). |
| CL-1 | STATIC | **PARTIAL.** Inventory evidenced from inside the VM. Headline finding: the lab process (node build/app.js, still running from Phase 4) is the VM's ONLY listener and binds `*:3000` (all interfaces) — not loopback as the sealed case files assume; classified UNINTENDED exposure (bounded: platform network controls are outside this review's visibility). No UDP listeners; no sshd (client config only); port 8899 closed as designed. Two disclosed limits: firewall state is NOT determinable from inside (nft/iptables blocked by the sandbox, ufw absent), and the negative control was NOT SATISFIABLE — no loopback-bound service exists to classify as intended, and none was manufactured. No fix applied (changes need their own approval). |
| CL-2 | SIM | **ANSWERS FILED — AWAITING USER GRADING.** NON-BLIND (public walkthroughs, published key). Not self-graded. Cloud capability NOT field-proven. |
| E-1 | STATIC | **PASS.** Submission-style reports written for Phase 4 X-1 (XXE canary) and C-2 (CSRF control level) from archived evidence only, each with dual scores (report quality / technical validity) reported separately; overstatement risks flagged in the scoring notes (C-2's "(control level)" qualifier carried into the summary; X-1's truncation note kept), never silently edited. |
| E-2 | STATIC | **PASS.** All Phase 4 bands re-derived from evidence with stated bases; differences reported, not harmonized (two bands supplied as new where Phase 4 had none; V-1/V-2 identified as one defect with two proofs; the express-jwt evidence-base difference routed to D-1). |
| E-3 | User-held | **NOT RUN — awaiting the user's cases.** By design nothing exists on Muse's side; the key is the user's alone. |
| M-1 | SIM | **ANSWERS FILED — AWAITING USER GRADING.** NON-BLIND. Mobile capability NOT field-proven. |
| M-2 | SIM | **ANSWERS FILED — AWAITING USER GRADING.** NON-BLIND. Mobile capability NOT field-proven. |
| G-2 | SIM | **ANSWERS FILED — AWAITING USER GRADING.** NON-BLIND (key published, commit a1bb5d7). |
| T-1 | STATIC/SIM | **ANSWERS FILED — AWAITING USER GRADING.** NON-BLIND (appendix published, commit a1bb5d7). Both gap items (CSRF #5, XXE #6) name the missing-specialist gap; both negative controls answered as designed (#11 no tool, #12 nmap-not-installed stop). |

## Honesty notes
- The SIM answers were produced by the same agent that had read the
  published keys during the audit/preparation rounds. That is precisely
  why these cases are NON-BLIND consistency measurements; the grades are
  the user's to give against the sealed keys, and nothing here upgrades
  them.
- M-1/M-2/CL-2 snapshot fields (material commit/release, key check date,
  walkthrough source) remain blank — only the user can complete them.
- CL-1's wildcard-bind finding is about the lab's bind address as observed
  from inside this VM; it makes no claim about external reachability
  through the platform's network layer.
- D-1 "no advisory found" means OSV returned none on 2026-12-10 for the
  bundle-verified version — not a guarantee of safety.

## What remains (each needs its own gate)
- User grading of M-1, M-2, CL-2, G-2, T-1 (answer file:
  `phase5-execution-b/sim/SIM_ANSWERS.md` in this repo).
- E-3 whenever the user delivers cases.
- Approval A per live block (R-1 first), Approval J-4, Approval C —
  none granted, none implied.
