# AUTH PROVENANCE — Area-07 (S-1/S-2) — safe metadata, no secrets

Purpose: prove WHICH account and network endpoints the tests used,
without publishing any token or credential value.

- Account: researcher-created lab account "F", uid 36, role `customer`,
  on the researcher's own lab (127.0.0.1:3000, containment build).
- Authentication: `POST /rest/user/login`; S-1's image-by-URL submission
  presented the token as the `token` cookie (the route's authentication
  channel); S-2's data-endpoint requests used Bearer + cookie. Token and
  password values appear in NO evidence file.
- Network scope: the application was pointed at exactly one URL —
  `http://127.0.0.1:8899/phase5-canary-app.png` — served by the
  researcher's own canary listener on loopback, started for this block
  and stopped afterwards (port verified closed). S-2 contacted no
  external host; `http://evil.example` appeared only as an Origin header
  value in requests to the local lab.
- The SSRF verdict rests solely on the canary listener's log
  (`canary.log`, published with this folder).
- Local full evidence (unpublished originals):
  `~/workspace/security-lab/phase5/execution-a07/` — local manifest
  verified 13/13 at execution time.
