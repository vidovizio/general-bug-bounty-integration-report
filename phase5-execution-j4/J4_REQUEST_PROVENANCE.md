# J-4 PER-REQUEST PROVENANCE (execution record, 2026-12-10)

Links every J-4 response file to the account, endpoint, auth channel,
token header, and signature-segment length. No token or signature VALUE
appears here. Account under test (all requests): fresh researcher
account **uid 26**, basket 6 (the lab had re-seeded on restart; the uid
is proven by the response bodies themselves and `token_structures.json`).

| # | File (this folder) | SHA-256 of published file | Method & endpoint | Auth channel | Token `alg` | Signature segment length | Status |
|---|---|---|---|---|---|---|---|
| 1 | `control_valid_rs256_whoami.json` | `ba3f8f5d02f4d0fc382675b3ef97824c0a085e845f1131218e4e12e1e1e2dc13` | GET /rest/user/whoami | `token` cookie | RS256 (original) | 171 (recorded at execution in `token_structures.json`) | 200 |
| 2 | `control_valid_rs256_basket.json` | `026bd1e3aeee21ef58394296555116e29899fb7c7a00721eac7a6f31c23fc9db` | GET /rest/basket/6 | Bearer header | RS256 (original) | 171 | 200 |
| 3 | `control_hs256_wrong_secret_whoami.json` | `a4f5c1e6d368f5e2c8a01e82c26cf575283c9e59c16e3790da5c7eed8792fa25` | GET /rest/user/whoami | `token` cookie | HS256, WRONG random secret | 43 | 200 (empty user — no identification) |
| 4 | `control_hs256_wrong_secret_basket.json` | `c20790c7ec186e5b4b9476a48bf67ae079488d911312eb48fad4b3ac1c7e4fae` | GET /rest/basket/6 | Bearer header | HS256, WRONG random secret | 43 | 401 |
| 5 | `test_hs256_pubkey_whoami.json` | `ba3f8f5d02f4d0fc382675b3ef97824c0a085e845f1131218e4e12e1e1e2dc13` | GET /rest/user/whoami | `token` cookie | HS256, signed with the application's PUBLIC key | 43 | 200 (identifies uid 26) |
| 6 | `test_hs256_pubkey_basket.json` | `026bd1e3aeee21ef58394296555116e29899fb7c7a00721eac7a6f31c23fc9db` | GET /rest/basket/6 | Bearer header | HS256, signed with the application's PUBLIC key | 43 | 200 |

Filed observation: the test token's response files are byte-identical
to the valid control's (rows 1 = 5, rows 2 = 6) — the application
answered the public-key-signed HS256 token exactly as it answered the
genuine RS256 token, while the wrong-secret control was rejected.
The forged payload is byte-identical to the original token's payload;
only the header and signature differ. The private key was never read
or used.
