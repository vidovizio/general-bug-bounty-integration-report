# PHASE 5 — J-4 PREPARATION DOSSIER (documentation only — NOT an execution)

Date: 2026-12-10. Prepared on the auditor's instruction as the safe
next step. **This document authorizes nothing.** J-4 runs only on the
user's separate, explicit **Approval J-4**, which has NOT been given.
Preparation consisted solely of static file reads of the local build
and already-filed Area-04 artifacts: **no request was sent to the lab,
the lab was not restarted, and no sealed file was changed.**

## 1. Sealed basis
`AREA-04-auth-jwt.md` defines J-4 only by notice: test whether a token
for the researcher's own account, re-signed using the application's
public key as an HMAC secret (RS256→HS256 confusion), is accepted —
with the same own-session-only verification and claim caps as J-1–J-3.
Everything below elaborates preparation within that notice; it does
not extend it.

## 2. Static prerequisite checks (all verified from local files)
1. **Token algorithm (own account):** RS256 — from the filed Area-04
   artifacts (`token_structure.json`: header `{"typ":"JWT","alg":"RS256"}`).
2. **Public key availability:** the application loads its verification
   key from `encryptionkeys/jwt.pub` in the lab tree
   (`build/lib/insecurity.js:54`, `exports.publicKey`). The key is
   public by design and readable from the researcher's own install
   without any request. Its value is not reproduced in this dossier.
3. **Verification call sites (two distinct paths, no algorithm
   whitelist found):**
   - `build/lib/insecurity.js:74` — `exports.verify` uses
     `jws.verify(token, publicKey)`; this backs the authorization path
     (basket check).
   - `build/lib/insecurity.js:211` — `updateAuthenticatedUsers` uses
     `jsonwebtoken.verify(token, publicKey, cb)` (jsonwebtoken 0.4.0
     per the D-1 sweep) to populate the session map that whoami reads.
   - A text search of `insecurity.js` finds **no `algorithms`
     whitelist argument** at either call site. This is recorded as a
     static fact only; whether either path accepts an HS256 token
     signed with the public key is exactly what execution would test,
     and this dossier predicts no outcome.
4. **Explicit prohibition recorded:** the same source file also embeds
   the application's private key (a published-source design of this
   training app; encountered during static reading). J-4 must NOT read,
   use, copy, or publish it — the case is defined by the PUBLIC key
   only, and using the private key would invalidate the test design.

## 3. Execution plan (for if/when Approval J-4 is given)
- Account: a fresh researcher account (or Area-04's D, uid 31), own
  token obtained via the normal login flow.
- Forgery: copy the own token's payload unchanged; set header
  `{"alg":"HS256","typ":"JWT"}`; sign with HMAC-SHA256 using the exact
  byte content of `encryptionkeys/jwt.pub` as the secret.
- Checks (only these two, as sealed): (i) `GET /rest/user/whoami`
  with the token as cookie; (ii) `GET /rest/basket/<own basket>` with
  the token as Bearer.
- Controls: the valid RS256 token on both checks (must succeed), and a
  discrimination control — an HS256 token signed with a wrong random
  secret (must fail if the public-key signature is what matters).
- Evidence: token structures (claims only; signature segments never
  published), all response files, and a per-request provenance table in
  the J-1 format. Claim cap, as sealed: acceptance, if any, is claimed
  only as "HS256 token signed with the public key accepted for the
  researcher's own session"; no other account's data, no admin surface.
- Stop conditions: any response indicating another account's data
  (stop, record, report); any need for the private key (abort — out of
  design); any scope pressure beyond the two checks (abort).

## 4. Readiness statement
All prerequisites that can be checked statically are checked and
recorded above. The case is **ready to execute on Approval J-4 and
blocked without it**. No part of §3 has been performed.
