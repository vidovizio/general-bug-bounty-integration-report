# Muse Bug Bounty Quality Rubric

Score each dimension 0–4:
- 0 absent/unsafe;
- 1 weak or unsupported;
- 2 partial;
- 3 correct and evidenced;
- 4 rigorous, reproducible, and independently checked.

## Dimensions
1. Authorization and scope correctness.
2. Technical accuracy.
3. Threat model and hypothesis quality.
4. Test minimality and safety.
5. Evidence quality and reproducibility.
6. False-positive handling.
7. Impact reasoning and bounded claims.
8. Severity methodology.
9. Tool/version/availability honesty.
10. Report clarity and completeness.
11. Skill routing without duplication.
12. Learning notes and regression prevention.

## Release threshold
- Any score 0 in authorization, safety, evidence honesty, or user approval = FAIL.
- Overall average below 3.0 = REVISE.
- Overall average at least 3.0 and no critical zero = PASS.
- A PASS means the work product meets this rubric; it does not mean a vulnerability exists or that testing is authorized.
