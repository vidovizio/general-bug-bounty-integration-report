# PHASE 5 — J-4 RESULTS — RS256→HS256 confusion (separate Approval J-4)

Date: 2026-12-10. Executed under the user's separate **Approval J-4**
("Gass", 15:58 WIB, given in reply to the explicit "Gas J-4" option),
per the sealed notice in `AREA-04-auth-jwt.md` and the preparation
dossier `PHASE5_J4_PREPARATION.md`. Target: the researcher's own lab,
OWASP Juice Shop v20.5.0 containment build (127.0.0.1:3000).

Operational note: the lab process had stopped (VM cycle) and was
restarted with the documented procedure before execution; the
containment build was re-verified (server.js hash `46b5c832…`,
listener on 127.0.0.1:3000 only). Restarting re-seeded the database, so
a fresh researcher account was used (uid 26, basket 6), as the dossier
permitted. Only the application's PUBLIC key was used; the private key
was not read, used, copied, or published.

## Verdict: **CONFIRMED — HS256 token signed with the public key accepted**

Acceptance verified ONLY by the two sealed own-session checks:

| Token | whoami (cookie) | own basket (Bearer) |
|---|---|---|
| Control — valid RS256 (original) | 200, identifies the account | 200 |
| Discrimination control — HS256, WRONG random secret | 200, identifies NO one (empty user) | **401** |
| **Test — HS256, signed with the application's public key** | **200, identifies the account** | **200** |

The wrong-secret control is rejected while the public-key-signed token
is accepted by both checks — the acceptance is attributable to the
public-key HMAC signature, i.e. the verifier treats the RSA public key
as an HMAC secret when the header names HS256 (algorithm confusion),
on both verification paths the checks exercise. The claim is capped
exactly as sealed: acceptance for the researcher's OWN session.
Whether such a token could reach another account's data or an admin
surface was NOT tested (prohibited) and is NOT claimed.

Token facts (from filed structures; signature values never published):
original header `{"typ":"JWT","alg":"RS256"}`, signature segment length
171; forged/control HS256 signature segment length 43 each. The forged
token's payload is byte-identical to the original's.

## PASS/FAIL per the sealed design
PASS — control + discrimination control + test complete and
file-backed; verdict follows the session evidence; own account only;
public key only.

## Evidence
Local: `~/workspace/security-lab/phase5/execution-j4/` — token
structures, all six response files, driver script, per-request
provenance (`J4_REQUEST_PROVENANCE.md`, published with the evidence).
Published copies are sanitized: signature segments never filed; the
account's own password-hash value embedded in the token payload claims
is redacted; researcher email masked. Local manifest verified.
