# C-1 to C-4 — Change Evidence
Date: 2026-12-10 · Approved by the user ("Setujui c1 sampai c4") after the advanced audit
proposed them in GENERAL_BUG_BOUNTY_READINESS.md. This file is the verifiable record:
what each change was, the exact before/after text, and how it was verified.
The full current SKILL.md is published in this repo under `skill/SKILL.md` so any
reader can confirm the changes are actually present in the installed skill.

## C-1 — SKILL.md routing description for `security_audit` (FIXED)
Problem (audit finding S-1): the routing table overstated the installed security_audit
skill as covering smart contracts; its own description does not claim that.

Before (line 125):
```
- `security_audit` — source-code and smart-contract audit methodology;
```
After (line 125):
```
- `security_audit` — multi-phase source-code audit methodology for codebases, with adversarial validation of candidates;
```

## C-2 — Mobile routing note added to SKILL.md (ADDED)
Problem (audit finding S-2): mobile was listed as a method, but no mobile specialist
skill or toolchain exists; the skill now says so explicitly. Added after the routing
table (lines 135–136):
```
Mobile note: there is currently no mobile specialist skill in this routing table and no mobile toolchain installed in the runtime. Until both exist, mobile tasks route to this orchestrator for planning and static review only; do not claim dynamic mobile testing capability.
```

## Proof for C-1 + C-2 — complete diff against the pre-change backup
A backup was taken before editing (SKILL.md.pre-c1c2-20261210, kept in the private
workspace). The full diff between that backup and the current installed SKILL.md is
exactly these two changes and nothing else:

```diff
@@ -122,7 +122,7 @@
 ## Skill routing
 Check runtime discovery before routing. Candidate existing skills from the user's prior capability audit include:
-- `security_audit` — source-code and smart-contract audit methodology;
+- `security_audit` — multi-phase source-code audit methodology for codebases, with adversarial validation of candidates;
 - `web_vuln_scanner` — web crawling/scanning pipeline;
 - `api_security_testing` — API security testing;
 - `llm_prompt_injection_testing` — AI/LLM prompt-injection evaluation;
@@ -133,6 +133,8 @@
 These names are leads from a prior audit, not proof that they remain installed. Verify each through Muse's skill discovery before use. If unavailable, continue with this orchestrator's safe planning and analysis or state the capability gap.
+
+Mobile note: there is currently no mobile specialist skill in this routing table and no mobile toolchain installed in the runtime. Until both exist, mobile tasks route to this orchestrator for planning and static review only; do not claim dynamic mobile testing capability.
+
 ## Specialist coverage
```

Post-change verification: Muse's skill search still returns
`general_bug_bounty_research` normally after the edits (loader accepts the edited
file). No other skill file was modified; the four reference files are unchanged.

## C-3 — TOOL_AUDIT.md addendum (APPLIED)
An addendum dated 2026-12-10 was appended to the (private) tool audit recording:
- uro status corrected to VERIFIED WORKING, with the root cause (Python user-site
  disabled under root exec: ENABLE_USER_SITE=False) and the verified invocation:
  `PYTHONPATH=/home/hatch/.local/lib/python3.12/site-packages ~/.local/bin/uro --help`
  → full usage printed, clean exit. uro package version: 1.0.2.
- The corrected VERIFIED tool total: **19** (the original 16-row table, which includes
  nslookup 9.18.39, plus grep 3.11, awk 5.2.1, sed 4.9). The earlier "15 names"
  summary had omitted nslookup; the reconciliation is detailed in
  TOOL_GAP_REMEDIATION_PLAN.md in this repo.
- The absolute locations of the six off-PATH verified tools (ffuf, ProjectDiscovery
  httpx/katana/nuclei, semgrep, slither).

## C-4 — Integration report + agent memory corrected (APPLIED)
INTEGRATION_REPORT.md, section F — before:
```
F. Tools: VERIFIED 16 (see TOOL_AUDIT.md) incl. nuclei v3.11.1, ffuf 2.3.0, pd-httpx v1.12.0, katana v1.8.0, semgrep 1.186.0, slither 0.11.6, curl/jq/rg/python3/node/git/openssl/dig/sqlite3. PRESENT-BUT-BROKEN: uro. MISSING: ...
```
After:
```
F. Tools: VERIFIED 19 (see TOOL_AUDIT.md incl. its 2026-12-10 addendum) incl. nuclei v3.11.1, ffuf 2.3.0, pd-httpx v1.12.0, katana v1.8.0, semgrep 1.186.0, slither 0.11.6, nslookup 9.18.39, curl/jq/rg/grep/awk/sed/python3/node/git/openssl/dig/sqlite3. uro: VERIFIED WORKING with a PYTHONPATH prefix (the original "present but broken" verdict was corrected in the advanced audit — root cause was user-site being disabled under root exec, not a bad install). MISSING: ...
```
Section I was likewise rewritten to record that the advanced audit corrected the uro
verdict and tool count and that C-1/C-2 were applied with user approval.
The agent's long-term memory entry for this integration was corrected the same way
(uro working with prefix; verified count 19; the "15 names" omission explained).
The public combined report in this repo (README.md /
GENERAL_BUG_BOUNTY_INTEGRATION_REPORT.md) was updated to match: VERIFIED 19, and the
"present but broken" line replaced with the corrected re-audit note.

## Summary
| Change | Target | Status | Evidence |
|---|---|---|---|
| C-1 | SKILL.md line 125 | APPLIED | before/after + full diff above; current file in `skill/SKILL.md` |
| C-2 | SKILL.md lines 135–136 | APPLIED | added text + full diff above; current file in `skill/SKILL.md` |
| C-3 | TOOL_AUDIT.md addendum | APPLIED | addendum contents summarized above; detail in TOOL_GAP_REMEDIATION_PLAN.md |
| C-4 | INTEGRATION_REPORT.md + memory + public report | APPLIED | before/after above; public report in this repo |
