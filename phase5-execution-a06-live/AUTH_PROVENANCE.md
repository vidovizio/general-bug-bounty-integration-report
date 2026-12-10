# AUTH PROVENANCE — Area-06 D-1 LIVE leg — safe metadata, no secrets

Purpose: prove WHICH account performed the in-app identification
registration, without publishing any token or credential value.

- Account: researcher-created lab account "F", uid 36, role `customer`,
  on the researcher's own lab (127.0.0.1:3000, containment build).
- Authentication: `POST /rest/user/login`; the feedback submission used
  that account's Bearer token plus the app's captcha flow. Token and
  password values appear in NO evidence file.
- The only state changed by this leg: one feedback record (id 17)
  authored by account F, and the application's own challenge tracker
  flipping "Vulnerable Library" to solved. No component flaw was
  exploited; no other account's data was touched.
- Tracker evidence is the application's public challenge list
  (`GET /api/Challenges`) captured before and after from the same
  session.
- Local full evidence (unpublished originals):
  `~/workspace/security-lab/phase5/execution-a06-live/` — local manifest
  verified 4/4 at execution time.
