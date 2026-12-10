# AUTH PROVENANCE — Area-04 (J-1/J-2/J-3) — safe metadata, no secrets

Purpose: prove WHICH authentication material the tests used, without
publishing any token, signature, or credential value.

- Researcher account: "D", lab uid 31, basket 11, role `customer`.
  Created fresh for this block via the normal registration flow on the
  researcher's own lab (127.0.0.1:3000, containment build).
- Token acquisition: `POST /rest/user/login` with the account's own
  password (password not recorded in any evidence file).
- Token structure (from the token itself; values redacted where they are
  credential material):
  - Header: `{"typ":"JWT","alg":"RS256"}`.
  - Claim keys present: `data` (id, username, email, password [hash —
    redacted in every published copy], role, deluxeToken, lastLoginIp,
    profileImage, totpSecret, isActive, createdAt, updatedAt,
    deletedAt), `bid`, `iat`.
  - **`exp` claim: ABSENT** (this is the filed basis for J-3 BLOCKED).
  - Signature segment: never written to any published file; local
    evidence records structure only.
- Forged variants were derived ONLY from D's own token: alg=none
  re-encode (J-1), payload-tampered re-encodes retaining the original —
  therefore invalid — signature (J-2). No other account's token, no
  signing secret, and no system file was used or sought.
- Acceptance checks (the only two used): `GET /rest/user/whoami` with
  the token presented as a cookie; `GET /rest/basket/11` (D's own
  basket) with the token as Bearer.
- Local full evidence (unpublished originals):
  `~/workspace/security-lab/phase5/execution-a04/` — local manifest
  verified 15/15 at execution time.
