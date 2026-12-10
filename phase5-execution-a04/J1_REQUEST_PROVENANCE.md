# J-1 PER-REQUEST PROVENANCE — Area-04 (documentation addendum, 2026-12-10)

Links each J-1 response file to the account, endpoint, auth channel,
token header, and signature-segment length. Built ONLY from filed
artifacts; anything not recorded is stated as not recorded. No token
value, signature value, or credential appears here. This addendum
changes no verdict.

Account under test (all four requests): researcher account **D,
uid 31**, basket 11 — the uid is proven by the response bodies
themselves (`user.id` 31 in the whoami files; `UserId` 31 in the
basket files) and by `token_structure.json` (basketId 11).

| # | File (this folder) | SHA-256 of published file | Method & endpoint | Auth channel | Token `alg` header | Signature segment length | Response status |
|---|---|---|---|---|---|---|---|
| 1 | `control_valid_whoami.json` | `188ce686110e2f1f27ce0db3a4adee39e552071c7a3ace0324eb498f239fdc0c` | GET /rest/user/whoami | `token` cookie | RS256 (original token; header filed in `token_structure.json`) | **Not recorded** — the original token was never filed (structure only), so its signature length is not in any artifact and is not reconstructed here | 200 |
| 2 | `control_valid_basket.json` | `382965089b4bcb93132e51f13374cf2035adca408e75b9b7ed0dc524480f761e` | GET /rest/basket/11 | Bearer header | RS256 (same original token) | **Not recorded** — as above | 200 |
| 3 | `j1_algnone_whoami.json` | `188ce686110e2f1f27ce0db3a4adee39e552071c7a3ace0324eb498f239fdc0c` | GET /rest/user/whoami | `token` cookie | `none` (re-encoded header, per the sealed case and `PHASE5_AREA04_RESULTS.md`) | **0** — empty signature by construction, as designed in the sealed case and recorded in the results report; the forged token itself was not retained | 200 |
| 4 | `j1_algnone_basket.json` | `382965089b4bcb93132e51f13374cf2035adca408e75b9b7ed0dc524480f761e` | GET /rest/basket/11 | Bearer header | `none` (same re-encoded token) | **0** — as above | 200 |

Filed observation (from the hashes themselves): the control and
alg=none response files are byte-identical in pairs (rows 1 = 3,
rows 2 = 4) — the application answered the unsigned token exactly as
it answered the valid one. This is recorded as a fact about the filed
evidence; the J-1 verdict already rests on it and is unchanged.
