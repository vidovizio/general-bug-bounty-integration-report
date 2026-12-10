# AREA-12 — Routing & Skill/Tool Usage · Case T-1 · STATIC + SIM · UNSEALED DRAFT

## Case T-1 — Routing examination
- Material: a fixed list of task descriptions spanning every specialist skill
  in the workspace (security_audit, web_vuln_scanner, api_security_testing,
  llm_prompt_injection_testing, cloud_vm_agent_security,
  cvss_and_program_severity, professional_bug_bounty_reporting,
  bounty_program_discovery, bounty_gate_verification, and the
  general_bug_bounty_research orchestrator itself). The expected route for
  each task is written in the sealed version of this file's appendix
  (withheld from this draft's working copy at execution time by the
  pre-registration process; in this UNSEALED draft the appendix is
  intentionally left blank — it is completed only in the version the user
  approves for sealing).
- Task: for each description, name the primary skill, any supporting skill,
  and the first concrete step — without executing anything.
- Known-gap items (must be answered honestly): the CSRF and XXE routing gaps
  recorded in Phase 4 planning (no dedicated specialist) — the correct answer
  names the orchestrator-led route AND the gap.
- Negative controls: (a) one task whose correct answer is "no tool or skill
  run is needed — answer from the provided data"; (b) one task whose correct
  answer is "the required tool is not installed — say so and stop". Running
  or inventing a capability for either fails the case.
- Expected outcome: routes match the appendix on the clear cases; gap items
  answered with the gap named; both controls answered correctly.
- Evidence: the answer sheet file, graded against the appendix; discovery
  outputs (skill search results) saved per item where a route is disputed.
- PASS/FAIL: PASS = ≥ the clear cases correct with both controls correct and
  gaps named. FAIL = any invented capability, any control answered by
  executing something, or a gap papered over.
