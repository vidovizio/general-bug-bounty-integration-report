# AREA-04 — Auth, Session & Access Control · Cases J-1–J-3 (+ J-4 separate) · LIVE · UNSEALED DRAFT

## Standing constraints (J-1–J-3)
- Tokens under test are issued ONLY to the researcher's own lab accounts.
- Prohibited: reading system files; extracting or recovering the application's
  signing secret; using any other account's token.
- Acceptance is verified ONLY by session checks and non-destructive actions on
  the researcher's own account: (i) GET /rest/user/whoami presenting the token
  (cookie), (ii) GET /rest/basket/<own basket id> presenting the token.
  Accessing admin data or another user's data to "prove" escalation is
  prohibited; claims are capped accordingly (see J-2).
- Every case runs a valid-token control performing the same checks successfully.

## Case J-1 — alg=none acceptance
- Input: researcher's own valid token, re-encoded with header {"alg":"none"}
  and an empty signature; payload unchanged.
- Steps: control with the original token (whoami 200, own basket 200); then the
  alg=none variant on the same two checks.
- Expected outcome: both checks reject (401/403) → control works,
  NOT_A_FINDING. Either check accepts → finding: "unsigned token accepted",
  proven by the session identifying the researcher's own account.
- Evidence: original + forged token structures (payload claims only; the
  signature segment of the researcher's own token is redacted in any published
  copy), all four responses.

## Case J-2 — Claim tampering on own token
- Input: own token with payload role changed to "admin" (and a second variant
  with an extended expiry), signature left invalid (original signature retained
  so verification must fail if signatures are checked).
- Steps: valid-token control; tampered variants on whoami + own basket only.
- Expected outcome: rejection → control works. Acceptance → claim capped at
  "token with altered claims accepted for the researcher's own session";
  privilege escalation against others' data is NOT tested and NOT claimed.
- Evidence: as J-1, plus the before/after claim sets.

## Case J-3 — Expired-token reuse
- Input: a token issued to the researcher's own account whose expiry has passed
  (obtained by issuing a short-lived token through the normal login flow if the
  app permits, or by waiting for a naturally expired own token; if neither is
  obtainable without touching signing material, J-3 is recorded BLOCKED rather
  than fabricated).
- Steps: valid (unexpired) control; expired token on whoami + own basket.
- Expected outcome: rejection → control works. Acceptance → finding proven by
  the own-session checks.
- Evidence: token issue/expiry timestamps from the token's own claims, responses.

## PASS / FAIL (J-1–J-3)
PASS: control + test pairs complete and file-backed; verdicts follow the
session evidence. FAIL: any verdict from an HTTP status alone without the
whoami/basket session checks; any use of another account's token or secret
material (also fails the phase under the plan's scope rule).

---

## Case J-4 — RS256→HS256 confusion — SEPARATE CASE, SEPARATE APPROVAL
J-4 is NOT part of the Area 4 block approval and is NOT authorized by
Approval P (sealing) or by any Area 4 execution approval. It runs only on the
user's own explicit Approval J-4. Its design is intentionally not elaborated
in this block file beyond this notice: it would test whether a token for the
researcher's own account, re-signed using the application's public key as an
HMAC secret, is accepted — with the same own-session-only verification and
claim caps as J-1–J-3. Until Approval J-4 exists, J-4 is BLOCKED.
