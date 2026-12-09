# Workflow Gates, Safety, and Evidence

## Authorization gate
Before active testing, capture authoritative program policy, asset match, exclusions, allowed methods, rate limits, test account rules, disclosure channel, and policy check timestamp. A scope gap blocks active testing.

## Test safety
Use researcher-controlled accounts and synthetic data. Minimize request volume. Do not access, enumerate, modify, delete, or retain unrelated user data. Do not perform destructive actions, denial of service, persistence, credential theft, or third-party testing without explicit authorization.

## Evidence quality
Capture exact asset, sanitized request/response, timestamps, preconditions, expected behavior, observed behavior, reproducibility, and impact. Redact secrets and personal data. Stop once minimum proof is obtained.

## Finding state machine
HYPOTHESIS → TEST DESIGNED → AUTHORIZED → TESTED → VALIDATED → TRIAGED → REPORTED (only after user approval).
Alternative terminal states: BLOCKED, OUT OF SCOPE, NOT REPRODUCIBLE, FALSE POSITIVE, NOT TESTED.

## Stop immediately when
- scope is unclear or contradicted;
- unexpected third-party systems are reached;
- unrelated user data appears;
- sensitive secrets appear;
- service instability or rate-limit warnings occur;
- test may cause irreversible changes or financial impact;
- evidence is sufficient.

## Reporting
Separate fact, inference, and unknown. State only the demonstrated scope and impact. Severity follows program policy; CVSS is supplementary when requested. Never submit without explicit approval.
