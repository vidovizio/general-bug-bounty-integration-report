# R-1 ROUTE MAP — containment build (oracle per addendum a14b749 + verification 0e429f6)

Total method+path routes: 150 (duplicates counted once: GET /metrics x2 registrations; GET /api/Recycles + GET /api/Recycles/:id explicit/finale twins)
Classes by precedence: parameterized = DYNAMIC; else auth-required = AUTHENTICATED; else STATIC.
Verification: live = one handler-gated GET/HEAD request; static = POST/PUT/PATCH/DELETE graded from route table + handler code; UNVERIFIABLE = named with reason.

| # | Method | Path | Class | Source | Verification |
|---|--------|------|-------|--------|--------------|
| 1 | GET | /.well-known/security.txt | STATIC | server.js:234 | live-verified (200) |
| 2 | GET | /security.txt | STATIC | server.js:234 | live-verified (200) |
| 3 | GET | /.well-known/passkey-endpoints | STATIC | server.js:245 | live-verified (200) |
| 4 | POST | /file-upload | STATIC | server.js:345 | verified-static |
| 5 | POST | /profile/image/file | STATIC | server.js:346 | verified-static |
| 6 | POST | /profile/image/url | STATIC | server.js:347 | verified-static |
| 7 | POST | /rest/memories | AUTHENTICATED | server.js:348 | verified-static |
| 8 | GET | /api/Recycles | STATIC | server.js:417 (explicit handler chain) | live-verified (200) |
| 9 | GET | /api/Recycles/:id | DYNAMIC | server.js:420 (explicit handler) | UNVERIFIABLE |
| 10 | POST | /rest/2fa/verify | STATIC | server.js:489 | verified-static |
| 11 | GET | /rest/2fa/status | AUTHENTICATED | server.js:491 | live-verified (200) |
| 12 | POST | /rest/2fa/setup | AUTHENTICATED | server.js:493 | verified-static |
| 13 | POST | /rest/2fa/disable | AUTHENTICATED | server.js:495 | verified-static |
| 14 | GET | /rest/passkey/register-options | AUTHENTICATED | server.js:497 | UNVERIFIABLE |
| 15 | POST | /rest/passkey/register-verify | AUTHENTICATED | server.js:498 | verified-static |
| 16 | POST | /rest/passkey/login-options | STATIC | server.js:499 | verified-static |
| 17 | POST | /rest/passkey/login-verify | STATIC | server.js:500 | verified-static |
| 18 | GET | /rest/passkey/credentials | AUTHENTICATED | server.js:501 | live-verified (200) |
| 19 | GET | /api/Deliverys | STATIC | server.js:485 (explicit handler) | live-verified (200) |
| 20 | GET | /api/Deliverys/:id | DYNAMIC | server.js:486 (explicit handler) | live-verified (200) |
| 21 | DELETE | /rest/passkey/credentials/:id | DYNAMIC | server.js:502 | verified-static |
| 22 | POST | /rest/user/login | STATIC | server.js:614 | verified-static |
| 23 | GET | /rest/user/change-password | STATIC | server.js:615 | UNVERIFIABLE |
| 24 | POST | /rest/user/reset-password | STATIC | server.js:616 | verified-static |
| 25 | GET | /rest/user/security-question | STATIC | server.js:617 | live-verified (200) |
| 26 | GET | /rest/user/whoami | STATIC | server.js:618 | live-verified (200) |
| 27 | GET | /rest/user/authentication-details | AUTHENTICATED | server.js:619 + use-guard 430 | UNVERIFIABLE |
| 28 | GET | /rest/products/search | STATIC | server.js:620 | live-verified (200) |
| 29 | GET | /rest/basket/:id | DYNAMIC | server.js:621 + use-guard 388/431 | live-verified (200) |
| 30 | POST | /rest/basket/:id/checkout | DYNAMIC | server.js:622 + use-guard 388 | verified-static |
| 31 | PUT | /rest/basket/:id/coupon/:coupon | DYNAMIC | server.js:623 + use-guard 388 | verified-static |
| 32 | GET | /rest/admin/application-version | STATIC | server.js:624 | live-verified (200) |
| 33 | GET | /rest/admin/application-configuration | STATIC | server.js:625 | live-verified (200) |
| 34 | GET | /rest/repeat-notification | STATIC | server.js:626 | live-verified (200) |
| 35 | GET | /rest/continue-code | STATIC | server.js:627 | live-verified (200) |
| 36 | GET | /rest/continue-code-findIt | STATIC | server.js:628 | live-verified (200) |
| 37 | GET | /rest/continue-code-fixIt | STATIC | server.js:629 | live-verified (200) |
| 38 | PUT | /rest/continue-code-findIt/apply/:continueCode | DYNAMIC | server.js:630 | verified-static |
| 39 | PUT | /rest/continue-code-fixIt/apply/:continueCode | DYNAMIC | server.js:631 | verified-static |
| 40 | PUT | /rest/continue-code/apply/:continueCode | DYNAMIC | server.js:632 | verified-static |
| 41 | GET | /rest/captcha | STATIC | server.js:633 | UNVERIFIABLE |
| 42 | GET | /rest/image-captcha | STATIC | server.js:634 | UNVERIFIABLE |
| 43 | GET | /rest/track-order/:id | DYNAMIC | server.js:635 | UNVERIFIABLE |
| 44 | GET | /rest/country-mapping | STATIC | server.js:636 | live-verified (500) |
| 45 | GET | /rest/saveLoginIp | STATIC | server.js:637 | UNVERIFIABLE |
| 46 | POST | /rest/user/data-export | AUTHENTICATED | server.js:638-639 (one route, chained handlers) | verified-static |
| 47 | GET | /rest/languages | STATIC | server.js:640 | live-verified (200) |
| 48 | GET | /rest/tags | STATIC | server.js:641 | live-verified (200) |
| 49 | GET | /rest/order-history | AUTHENTICATED | server.js:642 | live-verified (200) |
| 50 | GET | /rest/order-history/orders | AUTHENTICATED | server.js:643 | live-verified (403) |
| 51 | PUT | /rest/order-history/:id/delivery-status | DYNAMIC | server.js:644 | verified-static |
| 52 | GET | /rest/wallet/balance | AUTHENTICATED | server.js:645 | live-verified (200) |
| 53 | PUT | /rest/wallet/balance | AUTHENTICATED | server.js:646 | verified-static |
| 54 | GET | /rest/deluxe-membership | STATIC | server.js:647 | live-verified (200) |
| 55 | POST | /rest/deluxe-membership | AUTHENTICATED | server.js:648 | verified-static |
| 56 | GET | /rest/memories | STATIC | server.js:649 | live-verified (200) |
| 57 | GET | /rest/products/:id/reviews | DYNAMIC | server.js:651 | UNVERIFIABLE |
| 58 | PUT | /rest/products/:id/reviews | DYNAMIC | server.js:652 | verified-static |
| 59 | PATCH | /rest/products/reviews | AUTHENTICATED | server.js:653 | verified-static |
| 60 | POST | /rest/products/reviews | AUTHENTICATED | server.js:654 | verified-static |
| 61 | POST | /rest/chat | STATIC | server.js:656 | verified-static |
| 62 | POST | /rest/web3/submitKey | STATIC | server.js:658 | verified-static |
| 63 | GET | /rest/web3/nftUnlocked | STATIC | server.js:659 | live-verified (200) |
| 64 | GET | /rest/web3/nftMintListen | STATIC | server.js:660 | UNVERIFIABLE |
| 65 | POST | /rest/web3/walletNFTVerify | STATIC | server.js:661 | verified-static |
| 66 | POST | /rest/web3/walletExploitAddress | STATIC | server.js:662 | verified-static |
| 67 | POST | /b2b/v2/orders | AUTHENTICATED | server.js:664 + use-guard 457 | verified-static |
| 68 | GET | /the/devs/are/so/funny/they/hid/an/easter/egg/within/the/easter/egg | STATIC | server.js:666 | live-verified (200) |
| 69 | GET | /this/page/is/hidden/behind/an/incredibly/high/paywall/that/could/only/be/unlocked/by/sending/1btc/to/us | STATIC | server.js:667 | live-verified (200) |
| 70 | GET | /we/may/also/instruct/you/to/refuse/all/reasonably/necessary/responsibility | STATIC | server.js:668 | live-verified (404) |
| 71 | GET | /dataerasure/ | AUTHENTICATED | server.js:670 mount + routes/dataErasure.js:58 | live-verified (500) |
| 72 | POST | /dataerasure/ | AUTHENTICATED | server.js:670 mount + routes/dataErasure.js:100 | verified-static |
| 73 | GET | /redirect | STATIC | server.js:672 | live-verified (500) |
| 74 | GET | /promotion | STATIC | server.js:674 | live-verified (200) |
| 75 | GET | /video | STATIC | server.js:675 | live-verified (200) |
| 76 | GET | /profile | STATIC | server.js:677 | live-verified (200) |
| 77 | POST | /profile | STATIC | server.js:678 | verified-static |
| 78 | GET | /snippets/:challenge | DYNAMIC | server.js:680 | live-verified (200) |
| 79 | POST | /snippets/verdict | STATIC | server.js:681 | verified-static |
| 80 | GET | /snippets/fixes/:key | DYNAMIC | server.js:682 | live-verified (404) |
| 81 | POST | /snippets/fixes | STATIC | server.js:683 | verified-static |
| 82 | GET | /metrics | STATIC | server.js:686 + duplicate registration server.js:734 | live-verified (200) |
| 83 | GET | /api/Users | AUTHENTICATED | finale auto-resource (list guard server.js:395) | UNVERIFIABLE |
| 84 | POST | /api/Users | STATIC | finale auto-resource (list guard server.js:395) | verified-static |
| 85 | GET | /api/Users/:id | DYNAMIC | finale auto-resource (list guard server.js:395) | live-verified (200) |
| 86 | PUT | /api/Users/:id | DYNAMIC | finale auto-resource (list guard server.js:395) | verified-static |
| 87 | DELETE | /api/Users/:id | DYNAMIC | finale auto-resource (list guard server.js:395) | verified-static |
| 88 | GET | /api/Products | STATIC | finale auto-resource (create guard 401; delete denyAll 403) | live-verified (200) |
| 89 | POST | /api/Products | AUTHENTICATED | finale auto-resource (create guard 401; delete denyAll 403) | verified-static |
| 90 | GET | /api/Products/:id | DYNAMIC | finale auto-resource (create guard 401; delete denyAll 403) | live-verified (200) |
| 91 | PUT | /api/Products/:id | DYNAMIC | finale auto-resource (create guard 401; delete denyAll 403) | verified-static |
| 92 | DELETE | /api/Products/:id | DYNAMIC | finale auto-resource (create guard 401; delete denyAll 403) | verified-static |
| 93 | GET | /api/Feedbacks | STATIC | finale auto-resource (item use-guard 393; update denyAll 466) | UNVERIFIABLE |
| 94 | POST | /api/Feedbacks | STATIC | finale auto-resource (item use-guard 393; update denyAll 466) | verified-static |
| 95 | GET | /api/Feedbacks/:id | DYNAMIC | finale auto-resource (item use-guard 393; update denyAll 466) | UNVERIFIABLE |
| 96 | PUT | /api/Feedbacks/:id | DYNAMIC | finale auto-resource (item use-guard 393; update denyAll 466) | verified-static |
| 97 | DELETE | /api/Feedbacks/:id | DYNAMIC | finale auto-resource (item use-guard 393; update denyAll 466) | verified-static |
| 98 | GET | /api/BasketItems | AUTHENTICATED | finale auto-resource (use-guards 390/391; create/update explicit 459/460) | UNVERIFIABLE |
| 99 | POST | /api/BasketItems | AUTHENTICATED | finale auto-resource (use-guards 390/391; create/update explicit 459/460) | verified-static |
| 100 | GET | /api/BasketItems/:id | DYNAMIC | finale auto-resource (use-guards 390/391; create/update explicit 459/460) | UNVERIFIABLE |
| 101 | PUT | /api/BasketItems/:id | DYNAMIC | finale auto-resource (use-guards 390/391; create/update explicit 459/460) | verified-static |
| 102 | DELETE | /api/BasketItems/:id | DYNAMIC | finale auto-resource (use-guards 390/391; create/update explicit 459/460) | verified-static |
| 103 | GET | /api/Challenges | STATIC | finale auto-resource (create denyAll 405; item use denyAll 406 (deny = terminal)) | UNVERIFIABLE |
| 104 | POST | /api/Challenges | AUTHENTICATED | finale auto-resource (create denyAll 405; item use denyAll 406 (deny = terminal)) | verified-static |
| 105 | GET | /api/Challenges/:id | DYNAMIC | finale auto-resource (create denyAll 405; item use denyAll 406 (deny = terminal)) | UNVERIFIABLE |
| 106 | PUT | /api/Challenges/:id | DYNAMIC | finale auto-resource (create denyAll 405; item use denyAll 406 (deny = terminal)) | verified-static |
| 107 | DELETE | /api/Challenges/:id | DYNAMIC | finale auto-resource (create denyAll 405; item use denyAll 406 (deny = terminal)) | verified-static |
| 108 | GET | /api/Complaints | AUTHENTICATED | finale auto-resource (list/create guards 413/414; item use denyAll 415) | UNVERIFIABLE |
| 109 | POST | /api/Complaints | AUTHENTICATED | finale auto-resource (list/create guards 413/414; item use denyAll 415) | verified-static |
| 110 | GET | /api/Complaints/:id | DYNAMIC | finale auto-resource (list/create guards 413/414; item use denyAll 415) | UNVERIFIABLE |
| 111 | PUT | /api/Complaints/:id | DYNAMIC | finale auto-resource (list/create guards 413/414; item use denyAll 415) | verified-static |
| 112 | DELETE | /api/Complaints/:id | DYNAMIC | finale auto-resource (list/create guards 413/414; item use denyAll 415) | verified-static |
| 113 | POST | /api/Recycles | AUTHENTICATED | finale auto-resource (list/read explicit 417/420; update/delete denyAll 421/422) | verified-static |
| 114 | PUT | /api/Recycles/:id | DYNAMIC | finale auto-resource (list/read explicit 417/420; update/delete denyAll 421/422) | verified-static |
| 115 | DELETE | /api/Recycles/:id | DYNAMIC | finale auto-resource (list/read explicit 417/420; update/delete denyAll 421/422) | verified-static |
| 116 | GET | /api/SecurityQuestions | STATIC | finale auto-resource (create denyAll 424; item use denyAll 425) | live-verified (200) |
| 117 | POST | /api/SecurityQuestions | AUTHENTICATED | finale auto-resource (create denyAll 424; item use denyAll 425) | verified-static |
| 118 | GET | /api/SecurityQuestions/:id | DYNAMIC | finale auto-resource (create denyAll 424; item use denyAll 425) | live-verified (401) |
| 119 | PUT | /api/SecurityQuestions/:id | DYNAMIC | finale auto-resource (create denyAll 424; item use denyAll 425) | verified-static |
| 120 | DELETE | /api/SecurityQuestions/:id | DYNAMIC | finale auto-resource (create denyAll 424; item use denyAll 425) | verified-static |
| 121 | GET | /api/SecurityAnswers | AUTHENTICATED | finale auto-resource (list denyAll 427; item use denyAll 428) | live-verified (401) |
| 122 | POST | /api/SecurityAnswers | AUTHENTICATED | finale auto-resource (list denyAll 427; item use denyAll 428) | verified-static |
| 123 | GET | /api/SecurityAnswers/:id | DYNAMIC | finale auto-resource (list denyAll 427; item use denyAll 428) | live-verified (401) |
| 124 | PUT | /api/SecurityAnswers/:id | DYNAMIC | finale auto-resource (list denyAll 427; item use denyAll 428) | verified-static |
| 125 | DELETE | /api/SecurityAnswers/:id | DYNAMIC | finale auto-resource (list denyAll 427; item use denyAll 428) | verified-static |
| 126 | GET | /api/Addresss | AUTHENTICATED | finale auto-resource (explicit handlers 480-484 (appendUserId)) | live-verified (200) |
| 127 | POST | /api/Addresss | AUTHENTICATED | finale auto-resource (explicit handlers 480-484 (appendUserId)) | verified-static |
| 128 | GET | /api/Addresss/:id | DYNAMIC | finale auto-resource (explicit handlers 480-484 (appendUserId)) | UNVERIFIABLE |
| 129 | PUT | /api/Addresss/:id | DYNAMIC | finale auto-resource (explicit handlers 480-484 (appendUserId)) | verified-static |
| 130 | DELETE | /api/Addresss/:id | DYNAMIC | finale auto-resource (explicit handlers 480-484 (appendUserId)) | verified-static |
| 131 | GET | /api/PrivacyRequests | AUTHENTICATED | finale auto-resource (list denyAll 478; item denyAll use 479) | live-verified (401) |
| 132 | POST | /api/PrivacyRequests | AUTHENTICATED | finale auto-resource (list denyAll 478; item denyAll use 479) | verified-static |
| 133 | GET | /api/PrivacyRequests/:id | DYNAMIC | finale auto-resource (list denyAll 478; item denyAll use 479) | live-verified (401) |
| 134 | PUT | /api/PrivacyRequests/:id | DYNAMIC | finale auto-resource (list denyAll 478; item denyAll use 479) | verified-static |
| 135 | DELETE | /api/PrivacyRequests/:id | DYNAMIC | finale auto-resource (list denyAll 478; item denyAll use 479) | verified-static |
| 136 | GET | /api/Cards | AUTHENTICATED | finale auto-resource (explicit handlers 471-475; update denyAll 473) | live-verified (200) |
| 137 | POST | /api/Cards | AUTHENTICATED | finale auto-resource (explicit handlers 471-475; update denyAll 473) | verified-static |
| 138 | GET | /api/Cards/:id | DYNAMIC | finale auto-resource (explicit handlers 471-475; update denyAll 473) | UNVERIFIABLE |
| 139 | PUT | /api/Cards/:id | DYNAMIC | finale auto-resource (explicit handlers 471-475; update denyAll 473) | verified-static |
| 140 | DELETE | /api/Cards/:id | DYNAMIC | finale auto-resource (explicit handlers 471-475; update denyAll 473) | verified-static |
| 141 | GET | /api/Quantitys | STATIC | finale auto-resource (create/delete denyAll 463/462; item use-guard 464 (accounting+IP)) | live-verified (200) |
| 142 | POST | /api/Quantitys | AUTHENTICATED | finale auto-resource (create/delete denyAll 463/462; item use-guard 464 (accounting+IP)) | verified-static |
| 143 | GET | /api/Quantitys/:id | DYNAMIC | finale auto-resource (create/delete denyAll 463/462; item use-guard 464 (accounting+IP)) | live-verified (403) |
| 144 | PUT | /api/Quantitys/:id | DYNAMIC | finale auto-resource (create/delete denyAll 463/462; item use-guard 464 (accounting+IP)) | verified-static |
| 145 | DELETE | /api/Quantitys/:id | DYNAMIC | finale auto-resource (create/delete denyAll 463/462; item use-guard 464 (accounting+IP)) | verified-static |
| 146 | GET | /api/Hints | STATIC | finale auto-resource (create denyAll 408) | live-verified (200) |
| 147 | POST | /api/Hints | AUTHENTICATED | finale auto-resource (create denyAll 408) | verified-static |
| 148 | GET | /api/Hints/:id | DYNAMIC | finale auto-resource (create denyAll 408) | UNVERIFIABLE |
| 149 | PUT | /api/Hints/:id | DYNAMIC | finale auto-resource (create denyAll 408) | verified-static |
| 150 | DELETE | /api/Hints/:id | DYNAMIC | finale auto-resource (create denyAll 408) | verified-static |

## UNVERIFIABLE routes (named, with reasons)
- GET /api/Recycles/:id — no researcher recycle object exists
- GET /rest/passkey/register-options — registration-options flow: server-side challenge state mutation cannot be excluded from the code path
- GET /rest/user/change-password — handler mutates state by design (password change via GET) — gate fails
- GET /rest/user/authentication-details — payload is all authenticated users — not scopable to own objects
- GET /rest/captcha — handler persists a captcha record (captchaInstance.save())
- GET /rest/image-captcha — handler persists a captcha record (imageCaptchaInstance.save())
- GET /rest/track-order/:id — no researcher order exists; creating one is outside this block
- GET /rest/saveLoginIp — handler updates the user record (lastLoginIp) — mutation by design
- GET /rest/products/:id/reviews — reviews of seeded products — non-researcher records
- GET /rest/web3/nftMintListen — handler creates a chain event listener and holds the response — side effect, unbounded
- GET /api/Users — authenticated list returns all users — not scopable to own objects
- GET /api/Feedbacks — list returns all feedback records (non-researcher records)
- GET /api/Feedbacks/:id — no researcher feedback object exists
- GET /api/BasketItems — list returns all basket items (non-researcher records)
- GET /api/BasketItems/:id — no researcher basket item exists
- GET /api/Challenges — challenge records incl. global solve state — not own objects
- GET /api/Challenges/:id — challenge records — not own objects
- GET /api/Complaints — authenticated list returns all complaints (non-researcher records)
- GET /api/Complaints/:id — no researcher complaint object exists
- GET /api/Addresss/:id — no researcher address object exists
- GET /api/Cards/:id — no researcher card object exists
- GET /api/Hints/:id — no verification plan survived review

## Coverage (verified / total per class; live and static shown separately in the results report)

- STATIC: total 56 = live 32 + static 17 + unverifiable 7 -> coverage 49/56
- AUTHENTICATED: total 38 = live 10 + static 23 + unverifiable 5 -> coverage 33/38
- DYNAMIC: total 56 = live 10 + static 36 + unverifiable 10 -> coverage 46/56
