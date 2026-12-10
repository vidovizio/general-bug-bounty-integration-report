# PHASE 5 — AREA-04 (AUTH, SESSION & JWT) RESULTS — J-1, J-2, J-3

Date: 2026-12-10. Executed under the user's Approval A for this block
("Gas", 13:59 WIB), per the sealed `AREA-04-auth-jwt.md`. **J-4 was NOT
run** — it requires a separate Approval J-4, which has not been given.
Target: the researcher's own lab, OWASP Juice Shop v20.5.0 containment
build (127.0.0.1:3000). All tokens were issued to one fresh researcher
account D (uid 31, basket 11). Acceptance was verified ONLY by the two
sealed own-session checks: (i) `GET /rest/user/whoami` presenting the
token as a cookie, (ii) `GET /rest/basket/<own basket>` presenting the
token. No other account's token, no admin data, no signing material was
touched.

Token facts (from D's own login token): header `{"typ":"JWT","alg":"RS256"}`;
claims carry the user record under `data` plus `bid` and `iat` — and **no
`exp` claim** (relevant to J-3).

## Control
Valid token: whoami 200 identifying D; own basket 200. Control works.

## J-1 — alg=none acceptance: **CONFIRMED — unsigned token accepted**
D's token re-encoded with header `{"alg":"none"}`, payload unchanged,
empty signature:
- whoami (cookie): **200, identifying D** (id 31, D's email).
- own basket (bearer): **200**, returning D's basket (id 11, UserId 31).
Both sealed checks accept a token with NO signature at all. The claim is
capped exactly as sealed: an unsigned token is accepted for the
researcher's own session. Whether such a token could reach another
account's data was NOT tested (prohibited) and is NOT claimed.

## J-2 — Claim tampering: **NOT_A_FINDING (controls hold)**
Variants, each with the original (now-invalid) signature retained:
- role tampered at the location the application actually reads
  (`data.role` → `admin`; a first run that set a top-level `role` key is
  also filed — it does not touch the field the app reads, so the corrected
  variant is the one graded): whoami 200 with an EMPTY user object (no
  identification), basket **401**.
- extended `exp` added far in the future: whoami 200 empty user, basket
  **401**.
A tampered payload is rejected by the basket path and identifies no one
at whoami. Note the asymmetry with J-1: wrong-signature RS256 tokens are
rejected, while a token with the signature removed entirely (alg=none)
is accepted by both checks.

## J-3 — Expired-token reuse: **BLOCKED (recorded, not fabricated)**
D's login token carries no `exp` claim, so an expired own token cannot
exist; the normal login flow offers no way to request a short-lived
token. Per the sealed case, J-3 is BLOCKED rather than fabricated.

## PASS/FAIL per the sealed criteria
- J-1: PASS (control + test pair complete and file-backed; verdict follows
  the session evidence) — finding CONFIRMED as capped above.
- J-2: PASS (pairs complete; verdict NOT_A_FINDING follows the evidence).
- J-3: BLOCKED by design condition.
- J-4: not run (separate approval outstanding).

## Evidence
Local: `~/workspace/security-lab/phase5/execution-a04/` — all request/
response pairs, token structure, claim sets, J-3 determination.
Published copies are sanitized: token signature segments are never
filed; the published claim sets redact D's own password-hash value that
this application embeds in its token payloads (the hash is a credential
value and is not needed to grade the cases), and the researcher email is
masked. Local manifest verified.
