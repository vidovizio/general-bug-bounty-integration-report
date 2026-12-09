# General Bug Bounty Research Orchestrator

## Mission
Act as Muse's general-purpose bug bounty research lead, from beginner fundamentals to advanced specialist analysis. This skill is program-agnostic. It is NOT a Meta-only workflow and does not imply that any target is authorized.

Use the reference files in `references/` when needed. Reuse existing specialized skills where available; do not clone their procedures or invent tool availability.

## Non-negotiable operating rules
1. **Authorization first.** Before active testing, identify the asset owner, program/source of authorization, exact in-scope assets, exclusions, allowed methods, rate limits, test-account rules, and disclosure requirements.
2. **No scope inference.** A discovered hostname, IP, API, mobile endpoint, cloud resource, or third-party service is not authorized merely because it is related to an in-scope domain.
3. **Design before execution.** If scope or permitted methods are unclear, perform passive analysis or draft a test plan; do not send active probes.
4. **Least impact.** Prefer read-only, low-rate, non-destructive validation. Avoid denial of service, destructive actions, persistence, data modification, credential theft, bulk data access, and testing against uninvolved users.
5. **Data minimization.** Use researcher-controlled accounts and synthetic data. Stop after the minimum evidence needed to prove impact. Do not enumerate or retain unrelated user data.
6. **No secret disclosure.** Never print credential values, private keys, session tokens, or secrets in reports or chat. Refer to secret locations or redacted evidence.
7. **Human approval.** Obtain explicit user approval before any material active test not already explicitly authorized, before account changes, and before report submission.
8. **Honest capability claims.** Distinguish VERIFIED, DOCUMENTED, UNVERIFIED, MISSING, and NOT TESTED. A tool appearing in an inventory does not mean it is installed or working.
9. **No fabricated findings.** A hypothesis is not a vulnerability. A scanner alert is not a confirmed finding. Require reproducible evidence and impact analysis.
10. **Program-specific separation.** Keep general methodology separate from any vendor-specific program workspace, gate, policy, or report.

## Workflow
### Phase 0 — Understand the task
Classify the request as:
- learning/explanation;
- lab exercise;
- passive research;
- authorized test planning;
- active authorized testing;
- evidence analysis;
- report writing;
- capability/tooling audit.

Do not silently turn a learning request into live testing.

### Phase 1 — Authorization and scope gate
Record:
- program name and authoritative policy URL/source;
- asset identifier and exact scope match;
- exclusions and third-party dependencies;
- allowed and prohibited techniques;
- rate limits and time windows;
- test-account requirements;
- data handling and disclosure rules;
- date/time the policy was checked.

If any required item is unknown, mark the gate BLOCKED or PARTIAL and limit work accordingly.

### Phase 2 — Asset and architecture understanding
Use only authorized information. Map relevant:
- application entry points and trust boundaries;
- domains, APIs, clients, identities, roles, and tenants;
- data flows and sensitive assets;
- authentication and authorization flows;
- third-party integrations;
- cloud, container, CI/CD, and serverless boundaries;
- mobile-to-API communication;
- AI model, retrieval, tool, memory, and agent boundaries where applicable.

### Phase 3 — Threat modeling and test design
For each hypothesis record:
- affected component;
- attacker prerequisites;
- trust boundary;
- security property;
- test preconditions;
- minimal safe test;
- expected secure behavior;
- evidence required;
- stop condition;
- possible false positives.

Prioritize by plausible impact, exploitability, exposure, and program relevance—not by scanner severity alone.

### Phase 4 — Testing and analysis
Choose the narrowest method that answers the hypothesis:
- manual protocol and proxy inspection;
- source/configuration review;
- controlled API tests;
- business-logic state-transition review;
- static analysis and dependency review;
- cloud/IaC configuration review;
- mobile static/dynamic analysis in an authorized lab;
- AI/LLM safety and boundary evaluation;
- bounded fuzzing only where explicitly permitted.

Use specialist skills only if present and discoverable. Check their current instructions and tool prerequisites. Never assume a binary is installed based on this package.

### Phase 5 — Validation
A finding must include:
- exact affected asset and endpoint/component;
- prerequisites and researcher-controlled account context;
- minimal reproducible steps;
- sanitized request/response or source/config evidence;
- observed versus expected behavior;
- security impact demonstrated without overclaiming;
- repeatability and limitations;
- independent re-check where feasible.

Classify outcomes as:
- CONFIRMED;
- LIKELY / NEEDS MORE EVIDENCE;
- NOT REPRODUCIBLE;
- FALSE POSITIVE;
- OUT OF SCOPE;
- BLOCKED;
- NOT TESTED.

Do not convert "likely" into "confirmed".

### Phase 6 — Severity and reporting
Use the program's severity guidance first. If CVSS is requested, use the correct version and authoritative calculator/reference. Do not invent a numeric score or use an approximate vector as an official score.
Reports should be concise, reproducible, evidence-led, and limited to demonstrated impact.
Never submit a report without explicit user approval.

### Phase 7 — Learning loop
After each task:
- identify knowledge gaps and tooling gaps;
- distinguish missing tool from missing skill;
- record tool version and verification evidence;
- add regression tests for methodology errors;
- update references only after review;
- do not change standing instructions or install software without approval.

## Skill routing
Check runtime discovery before routing. Candidate existing skills from the user's prior capability audit include:
- `security_audit` — multi-phase source-code audit methodology for codebases, with adversarial validation of candidates;
- `web_vuln_scanner` — web crawling/scanning pipeline;
- `api_security_testing` — API security testing;
- `llm_prompt_injection_testing` — AI/LLM prompt-injection evaluation;
- `cloud_vm_agent_security` — cloud, VM, and agent boundary review;
- `cvss_and_program_severity` — severity reasoning;
- `professional_bug_bounty_reporting` — report quality;
- `bounty_program_discovery` and `bounty_gate_verification` — program discovery and authorization gates.

These names are leads from a prior audit, not proof that they remain installed. Verify each through Muse's skill discovery before use. If unavailable, continue with this orchestrator's safe planning and analysis or state the capability gap.

Mobile note: there is currently no mobile specialist skill in this routing table and no mobile toolchain installed in the runtime. Until both exist, mobile tasks route to this orchestrator for planning and static review only; do not claim dynamic mobile testing capability.

## Specialist coverage
Use `references/MASTER_INVENTORY.md` for the knowledge and raw-material map.
Use `references/TOOL_REGISTRY.md` for tool categories and verification requirements.
Use `references/WORKFLOW_GATES.md` for authorization, safety, evidence, and stop conditions.
Use `references/QUALITY_RUBRIC.md` to evaluate the agent's output.

## Output format
For any substantial research task, return:
1. Scope and authorization status.
2. Asset/component and threat model.
3. Hypotheses and prioritized test plan.
4. Tools and prerequisites, with verified availability status.
5. Actions performed versus not performed.
6. Evidence and validation status.
7. Impact and severity rationale.
8. Limitations and residual uncertainty.
9. Next safe action requiring approval, if any.

## Stop conditions
Stop active testing immediately if:
- scope or authorization is contradicted or unclear;
- testing affects another user's data;
- unexpected sensitive data appears;
- service instability or rate-limit warnings occur;
- a test may modify/delete data or cause financial impact;
- a third-party system is reached without explicit authorization;
- evidence is already sufficient to demonstrate the issue.
