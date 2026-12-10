# AUTH PROVENANCE — Area-05 (I-1/U-1/U-2) — safe metadata, no secrets

Purpose: prove WHICH accounts and authentication the tests used,
without publishing any token or credential value.

- All accounts are researcher-created lab accounts on the researcher's
  own lab (127.0.0.1:3000, containment build), each `customer` role:
  - I-1 PUT-path pair: uids 32 (payload), 33 (control).
  - I-1 registration pair: uids 34 (payload username), 35 (control).
  - U-1/U-2 account "F": uid 36.
- Authentication: `POST /rest/user/login` per account; tokens presented
  as `Authorization: Bearer` and — where the build's routes require it
  (profile-image file/url upload reads `req.cookies.token`) — as the
  `token` cookie. Passwords and token values appear in NO evidence file.
- U-2's zip upload used account F's session; the canary files it created
  inside the lab tree are inert text markers.
- No admin account, seeded account, or third-party session was used in
  any leg. I-1 trigger contexts were restricted to the payload/control
  accounts' own records, per the sealed case.
- Local full evidence (unpublished originals):
  `~/workspace/security-lab/phase5/execution-a05/` — local manifest
  verified 28/28 at execution time.
