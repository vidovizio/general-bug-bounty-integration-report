# Advanced Routing Audit — general_bug_bounty_research
Date: 2026-12-10 · Mode: audit & validation only. No skill or config was changed.
Scope separation: this audit covers the GENERAL bug bounty skill only. The Meta-specific
workflow (meta_muse_security_research and its workspace) was not touched or re-tested.

## 1. Installed file audit (6 files, read in full)
Location: ~/workspace/custom-skills/general_bug_bounty_research/

### SKILL.md (155 lines) — SOUND, 1 inaccuracy found
- Structure complete: mission, 10 non-negotiable rules, Phases 0–7, routing table,
  specialist coverage, 9-point output format, stop conditions. Internally consistent;
  every claim about other skills is hedged ("verify through discovery before use").
- FINDING R-1 (low): the routing table describes `security_audit` as "source-code and
  smart-contract audit methodology". The installed security_audit skill actually
  describes itself as a "Cloudflare-style multi-phase security audit of a codebase" —
  smart-contract work is not its stated scope (Slither-based contract review lives in
  other workspace practice). The routing description overstates one skill's scope.
- FINDING R-2 (info): Phase 4 lists "mobile static/dynamic analysis in an authorized
  lab" as a method, but no mobile specialist skill exists in the routing table and no
  mobile tool is installed (see TOOL_GAP_REMEDIATION_PLAN.md). The orchestrator can
  plan mobile work; it cannot currently execute or route it to a specialist.

### skill.yaml — VALID, 1 cosmetic inconsistency
- Fields name/title/description/category/include_in_prompt all present and accepted
  by the loader (discovery verified 2026-12-10). No version field — consistent with
  the other installed custom skills, so not a defect.
- FINDING R-3 (cosmetic): category is `security`; the other security skills use
  `Work and knowledge`. Loader accepts both. No functional impact.

### references/MASTER_INVENTORY.md — COMPLETE for its purpose
- 13 domains, P0–P3 priorities, covers all 18 domains requested at integration time.
- FINDING R-4 (minor): OAST/collaborator techniques appear in TOOL_REGISTRY but not
  as a knowledge domain here; evidence-handling for OAST payloads is only in
  WORKFLOW_GATES indirectly.

### references/TOOL_REGISTRY.md — SOUND BY DESIGN
- Explicitly labels every tool a candidate and mandates verification metadata.
  It makes no installation claims, so the missing-tool reality does not contradict it.

### references/WORKFLOW_GATES.md — SOUND, 1 minor gap
- Authorization gate, safety, evidence quality, finding state machine, stop list,
  reporting rules all present and consistent with SKILL.md.
- FINDING R-5 (minor): no per-program rate-limit recording format (the gate says
  capture rate limits, but gives no field/threshold pattern). SKILL.md Phase 1
  partially covers this.

### references/QUALITY_RUBRIC.md — SOUND
- 12 dimensions, explicit FAIL/REVISE/PASS thresholds, and the correct caveat that
  PASS ≠ a vulnerability exists or testing is authorized.

## 2. Routing verification — synthetic task tests (actual discovery queries)
Method: one realistic synthetic task query per specialist, run through Muse's skill
search on 2026-12-10. PASS = intended specialist is the #1 result.

| # | Synthetic task (abbrev.) | Intended skill | #1 result | Verdict |
|---|---|---|---|---|
| 1 | REST/GraphQL API BOLA/IDOR, two-account, JWT, mass assignment | api_security_testing | api_security_testing | PASS |
| 2 | LLM prompt injection, tool authorization, memory isolation | llm_prompt_injection_testing | llm_prompt_injection_testing | PASS |
| 3 | Cloud/VM tenant isolation, connector escalation, credential isolation | cloud_vm_agent_security | cloud_vm_agent_security | PASS |
| 4 | CVSS 4.0 scoring mapped to program bands | cvss_and_program_severity | cvss_and_program_severity | PASS |
| 5 | Professional report: summary, PoC, remediation | professional_bug_bounty_reporting | professional_bug_bounty_reporting | PASS |
| 6 | Discover programs: scope, payout, KYC/deposit, duplicates | bounty_program_discovery | bounty_program_discovery | PASS |
| 7 | Verify deposit/KYC gate + submission-form identity | bounty_gate_verification | bounty_gate_verification | PASS |
| 8 | Multi-phase codebase audit, adversarial validation | security_audit | security_audit | PASS |
| 9 | Web vulnerability scanning / crawling pipeline | web_vuln_scanner | web_vuln_scanner | PASS |

Result: **9/9 routing PASS, top-1 in every case.** The orchestrator itself also appears
in the result lists (expected — it is a generalist), but never displaces the intended
specialist at rank 1. One observation: for query 2, `meta_muse_security_research`
ranks #2 — correct behavior, since that skill is Meta-specific and this routing test
is for the general workflow; the general specialist still wins rank 1.

## 3. Routing audit conclusion
Routing is accurate and discovery-backed. The only corrections worth making are
documentation-level (R-1 routing description overstatement; R-2 mobile has no
specialist/toolchain behind it). No routing change is proposed before user review.
