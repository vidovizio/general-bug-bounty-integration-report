# D-1 — Dependency advisory sweep (STATIC, Approval B) — Phase 5 execution-B evidence

Build: OWASP Juice Shop v20.5.0 · Inventory: root package.json, 53 prod + 44 dev = 97 direct · Advisory source: OSV (api.osv.dev), checked 2026-12-10 · Installed versions read from node_modules/<pkg>/package.json · Usage: require() occurrences in build/*.js · 42 dev-side packages (mostly @types/* and dev tooling) are NOT installed in the release bundle — recorded as such, never version-guessed from the declared range.

| # | Package | Tag | Installed | Advisories (OSV) | Required in build | Classification |
|---|---------|-----|-----------|------------------|-------------------|----------------|
| 1 | @ai-sdk/openai-compatible | prod | 2.0.63 | — | chat.js | no advisory found |
| 2 | @fontsource/roboto | prod | 5.3.0 | — | — | no advisory found |
| 3 | @simplewebauthn/server | prod | 14.0.3 | — | passkey.js, passkey.js, passkey.test.js | no advisory found |
| 4 | ai | prod | 6.0.238 | — | chat.js | no advisory found |
| 5 | beercss | prod | 4.0.23 | — | — | no advisory found |
| 6 | clarinet | prod | 0.12.6 | — | utils.js | no advisory found |
| 7 | compression | prod | 1.8.1 | GHSA-vc2v-76pw-4v95 | server.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 8 | config | prod | 3.3.12 | — | cypress.config.js, datacreator.js, antiCheat.js | no advisory found |
| 9 | cookie-parser | prod | 1.4.7 | — | server.js | no advisory found |
| 10 | cookieconsent | prod | 3.1.1 | — | — | no advisory found |
| 11 | cors | prod | 2.8.6 | — | server.js | no advisory found |
| 12 | errorhandler | prod | 1.5.2 | — | server.js | no advisory found |
| 13 | ethers | prod | 6.17.0 | — | checkKeys.js, nftMint.js, web3Wallet.js | no advisory found |
| 14 | express | prod | 4.22.2 | — | dataErasure.js, server.js | no advisory found |
| 15 | express-ipfilter | prod | 1.4.0 | — | server.js | no advisory found |
| 16 | express-jwt | prod | 0.1.3 | GHSA-6g6m-m6h5-w9gf | insecurity.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 17 | express-rate-limit | prod | 7.5.1 | — | server.js | no advisory found |
| 18 | express-robots-txt | prod | 0.5.0 | — | server.js | no advisory found |
| 19 | express-security.txt | prod | 2.0.0 | — | server.js | no advisory found |
| 20 | file-stream-rotator | prod | 1.0.0 | — | server.js | no advisory found |
| 21 | file-type | prod | 16.5.4 | GHSA-5v7r-6r5c-r473 | profileImageFileUpload.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 22 | finale-rest | prod | 1.2.2 | — | server.js | no advisory found |
| 23 | hashids | prod | 2.3.0 | — | continueCode.js, restoreProgress.js | no advisory found |
| 24 | hbs | prod | 4.2.1 | GHSA-7f5c-rpf4-86p8 | — | known-vulnerable, reachability not established |
| 25 | helmet | prod | 4.6.0 | — | server.js | no advisory found |
| 26 | html-entities | prod | 1.4.0 | — | datacreator.js, challengeUtils.js, dataErasure.js | no advisory found |
| 27 | i18n | prod | 0.11.1 | — | server.js | no advisory found |
| 28 | js-yaml | prod | 3.15.0 | GHSA-2883-xcg3-v3hh, GHSA-5p4m-2wfm-xmqj | staticData.js, lintConfig.js, fileUpload.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 29 | jsonwebtoken | prod | 0.4.0 | GHSA-8cf7-32gw-wr33, GHSA-c7hr-j4mj-j2w6, GHSA-hjrf-2m68-5959, GHSA-qwph-4952-7xr6 | insecurity.js, authenticatedUsers.js, passkey.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 30 | libxml2-wasm | prod | 0.7.1 | — | — | no advisory found |
| 31 | marsdb | prod | 0.6.11 | GHSA-5mrr-rgp6-x4gr | mongodb.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 32 | material-icons | prod | 1.13.14 | — | — | no advisory found |
| 33 | morgan | prod | 1.11.0 | GHSA-9f6g-j8ch-79g4, GHSA-jxfw-x594-9x9m | server.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 34 | multer | prod | 2.4.0 | GHSA-q7qp-rjg7-q26m | server.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 35 | notevil | prod | 1.3.3 | GHSA-8g4m-cjm2-96wq | b2bOrder.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 36 | otplib | prod | 13.4.1 | — | cypress.config.js, 2fa.js, 2fa.test.js | no advisory found |
| 37 | pdfkit | prod | 0.11.0 | — | order.js | no advisory found |
| 38 | prom-client | prod | 15.1.3 | — | chat.js, metrics.js, server.js | no advisory found |
| 39 | proxy-agent | prod | 8.0.2 | — | utils.js, utils.unit.test.js | no advisory found |
| 40 | pug | prod | 3.0.4 | — | userProfile.js, videoHandler.js | no advisory found |
| 41 | sanitize-filename | prod | 1.6.4 | — | insecurity.js | no advisory found |
| 42 | sanitize-html | prod | 1.4.2 | GHSA-3j7m-hmh3-9jmp, GHSA-cgfm-xwp7-2cvr, GHSA-cv27-6wvh-8x7j, GHSA-jxwj-j7wr-gfrw, GHSA-mjxr-4v3x-q3m4, GHSA-qhxp-v273-g94h, GHSA-rjqq-98f6-6j3r, GHSA-rm97-x556-q36h, GHSA-x3q4-9hxx-gx8m, GHSA-xc6g-ggrc-qq4r | challengeUtils.js, insecurity.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 43 | semver | prod | 7.8.5 | — | validateDependencies.js, validateDependenciesBasic.js, validatePreconditions.js | no advisory found |
| 44 | sequelize | prod | 6.37.8 | — | challengeUtils.js, noUpdate.js, address.js | no advisory found |
| 45 | serve-index | prod | 1.9.2 | — | server.js | no advisory found |
| 46 | socket.io | prod | 4.8.4 | — | registerWebsocketEvents.js | no advisory found |
| 47 | sqlite3 | prod | 5.1.7 | — | — | no advisory found |
| 48 | svg-captcha | prod | 1.4.0 | — | imageCaptcha.js | no advisory found |
| 49 | swagger-ui-express | prod | 5.0.1 | — | server.js | no advisory found |
| 50 | unzipper | prod | 0.12.5 | — | fileUpload.js | no advisory found |
| 51 | winston | prod | 3.19.0 | — | logger.js | no advisory found |
| 52 | z85 | prod | 0.0.2 | — | insecurity.js, insecurity.unit.test.js | no advisory found |
| 53 | zod | prod | 4.4.3 | GHSA-mrhx-c7xc-m3w5 | config.schema.js, chat.js | finding (static six-field; exploitation not tested — D-1 rule) |
| 54 | @cyclonedx/cyclonedx-npm | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 55 | @eslint/js | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 56 | @istanbuljs/nyc-config-typescript | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 57 | @types/clarinet | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 58 | @types/compression | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 59 | @types/config | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 60 | @types/cookie-parser | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 61 | @types/cors | dev | 2.8.19 | — | — | no advisory found |
| 62 | @types/cross-spawn | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 63 | @types/diff | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 64 | @types/errorhandler | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 65 | @types/exif | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 66 | @types/express | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 67 | @types/express-jwt | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 68 | @types/i18n | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 69 | @types/js-yaml | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 70 | @types/jsonwebtoken | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 71 | @types/jws | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 72 | @types/lodash | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 73 | @types/morgan | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 74 | @types/multer | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 75 | @types/node | dev | 26.1.2 | — | — | no advisory found |
| 76 | @types/pdfkit | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 77 | @types/pug | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 78 | @types/sanitize-html | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 79 | @types/semver | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 80 | @types/sequelize | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 81 | @types/serve-index | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 82 | @types/supertest | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 83 | @types/swagger-ui-express | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 84 | @types/unzipper | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 85 | concurrently | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 86 | cypress | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 87 | diff | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 88 | eslint | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 89 | exif | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 90 | globals | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 91 | neostandard | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 92 | nyc | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 93 | socket.io-client | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 94 | supertest | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 95 | tsx | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 96 | typescript | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |
| 97 | typescript-eslint | dev | NOT INSTALLED | — | — | not installed in the release bundle (declared only — no runtime presence) |

## D-1 verdict notes
- Rows: 97/97 present. Findings (six-field, static): 11 — compression 1.8.1, express-jwt 0.1.3 (GHSA-6g6m-m6h5-w9gf — an OSV-sourced advisory; Phase 4 had recorded no independent CVE claim for it), file-type 16.5.4, js-yaml 3.15.0, jsonwebtoken 0.4.0, marsdb 0.6.11, morgan 1.11.0, multer 2.4.0, notevil 1.3.3, sanitize-html 1.4.2 (10 OSV IDs incl. GHSA-3j7m-hmh3-9jmp = CVE-2016-1000237), zod 4.4.3. Reachability evidence for each = require() path in build/*.js (static); runtime exploitation is NOT part of D-1 and was not performed.
- Known-vulnerable, reachability not established: hbs 4.2.1 (advisory present, no require() found in build).
- Negative controls: 43 rows 'no advisory found' (e.g. @simplewebauthn/server, ai, beercss classified clean) AND sanitize-html 1.4.2 found fully fielded — both control directions hold.
- The optional LIVE report leg (in-app reporting) was NOT run — it needs Approval A.
- Caveat: OSV coverage is what OSV indexes; 'no advisory found' means none returned by OSV on the check date, not a guarantee of safety.
