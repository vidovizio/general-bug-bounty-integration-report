# R-1 ORACLE VERIFICATION RECORD (static verification under the approved oracle change)

Executed 2026-12-10 after the user's "SETUJU R-1 ORACLE CHANGE". This is
static, file-level verification only — no request, scanner, listener, or
testing of any kind was performed, and R-1 execution still requires a
separate Approval A.

## Method
- Pristine reference: the original release tarball retained on disk,
  `juice-shop-20.5.0_node24_linux_x64.tgz`, MD5 verified against the
  publisher's file: `a2601b603b820be00f226cc40fcaab28` (match). Its
  `build/` tree was extracted to a temporary directory outside the lab
  and compared against the live containment build.
- Oracle-file discovery: every `.js` file in the pristine build tree
  whose content matches a route-registration pattern
  (`.get/.post/.put/.delete/.patch/.use(` calls or Router construction)
  — 100 files. This sweep deliberately over-includes (test files and
  config that merely call similar methods); the runtime registration
  sources (server.js, routes/*, lib/*) are a subset and are all covered.
- Each file's SHA-256 was computed in both trees and compared.
- Route registrations in server.js were extracted (method + path pairs)
  from the pristine backup and from the patched file and compared as sets.

## Results
- Files compared: 100 — **99 IDENTICAL**, **1 PATCHED as expected**
  (`build/server.js`: pristine `c60d8a75c6748c52e51e702d9eefd4610750d6b6ecebee04b6226cdd07f79601`
  → containment `46b5c832e740a4b4b9b0902d6009ae163ad491b3196278fe88ac0d872c664235`),
  **0 unexpected mismatches**.
- server.js route registrations: pristine 155 method+path pairs, patched
  155 pairs, **sets identical** — the containment changed no registration.
- Full per-file hash table: `oracle_verification.json` in the local
  Phase 5 workspace (this record's evidence); summary rows below are the
  runtime-relevant subset.

## Runtime-relevant oracle files (subset)

| File | Pristine SHA-256 (prefix) | Current | Status |
|------|---------------------------|---------|--------|
| build/lib/antiCheat.js | 495931bb39e95c3a… | 495931bb39e95c3a… | IDENTICAL |
| build/lib/challengeUtils.js | f594c714b0c867bf… | f594c714b0c867bf… | IDENTICAL |
| build/lib/insecurity.js | 0f21e927a94a4cb9… | 0f21e927a94a4cb9… | IDENTICAL |
| build/lib/startup/customizeApplication.js | 17ca348a5f0015ba… | 17ca348a5f0015ba… | IDENTICAL |
| build/lib/startup/customizeEasterEgg.js | f840bfb89439def8… | f840bfb89439def8… | IDENTICAL |
| build/lib/startup/registerWebsocketEvents.js | a5f054f2329c8961… | a5f054f2329c8961… | IDENTICAL |
| build/lib/startup/validateConfig.js | de5889371857c712… | de5889371857c712… | IDENTICAL |
| build/lib/startup/validatePreconditions.js | 6b92fc71947226a4… | 6b92fc71947226a4… | IDENTICAL |
| build/lib/terraformCustomization.js | c25f8b6ac43a9162… | c25f8b6ac43a9162… | IDENTICAL |
| build/lib/utils.js | f7995bc73e336ed8… | f7995bc73e336ed8… | IDENTICAL |
| build/lib/webhook.js | 2b62630070a839c3… | 2b62630070a839c3… | IDENTICAL |
| build/routes/2fa.js | eb67b4e36acc27a6… | eb67b4e36acc27a6… | IDENTICAL |
| build/routes/appVersion.js | 62e072a317fb9ecc… | 62e072a317fb9ecc… | IDENTICAL |
| build/routes/changePassword.js | d09bc5ffa8189261… | d09bc5ffa8189261… | IDENTICAL |
| build/routes/chat.js | f2b9fc6c630443d6… | f2b9fc6c630443d6… | IDENTICAL |
| build/routes/countryMapping.js | fa8615504c999458… | fa8615504c999458… | IDENTICAL |
| build/routes/currentUser.js | 27efa0973dd94127… | 27efa0973dd94127… | IDENTICAL |
| build/routes/dataErasure.js | ab842649afcdc31c… | ab842649afcdc31c… | IDENTICAL |
| build/routes/dataExport.js | 6517142eea08c0d2… | 6517142eea08c0d2… | IDENTICAL |
| build/routes/deluxe.js | 976de7663f1a0131… | 976de7663f1a0131… | IDENTICAL |
| build/routes/login.js | 047045a8bbb4fd8a… | 047045a8bbb4fd8a… | IDENTICAL |
| build/routes/metrics.js | c55f76f64729f91d… | c55f76f64729f91d… | IDENTICAL |
| build/routes/nftMint.js | 85a1dc56303f8308… | 85a1dc56303f8308… | IDENTICAL |
| build/routes/order.js | 5046b5f07c101926… | 5046b5f07c101926… | IDENTICAL |
| build/routes/orderHistory.js | c2ec41095e0f389e… | c2ec41095e0f389e… | IDENTICAL |
| build/routes/passkey.js | f557c04635c378e2… | f557c04635c378e2… | IDENTICAL |
| build/routes/profileImageFileUpload.js | d76e0d5b437f21af… | d76e0d5b437f21af… | IDENTICAL |
| build/routes/profileImageUrlUpload.js | 1ff2af436148dcf5… | 1ff2af436148dcf5… | IDENTICAL |
| build/routes/resetPassword.js | abd4895763571b17… | abd4895763571b17… | IDENTICAL |
| build/routes/updateUserProfile.js | 963e8198fcb07e25… | 963e8198fcb07e25… | IDENTICAL |
| build/routes/userProfile.js | fdbd041d7cfdfc24… | fdbd041d7cfdfc24… | IDENTICAL |
| build/routes/verify.js | 3c0b7ae771ab9626… | 3c0b7ae771ab9626… | IDENTICAL |
| build/routes/videoHandler.js | c2f216f984a6e69f… | c2f216f984a6e69f… | IDENTICAL |
| build/routes/vulnCodeSnippet.js | 7fe6d320335d10f8… | 7fe6d320335d10f8… | IDENTICAL |
| build/routes/web3Wallet.js | e9b06a8444b186f4… | e9b06a8444b186f4… | IDENTICAL |
| build/server.js | c60d8a75c6748c52… | 46b5c832e740a4b4… | PATCHED (expected, server.js only) |

## Standing
- The R-1 oracle is now formally the CONTAINMENT build, per the user's
  approval: `build/server.js` must hash to `46b5c832…` at execution; every
  other oracle file must hash to its pristine v20.5.0 value (verified
  above as the current state).
- Any R-1 result will be valid for the containment build only and must
  cite the addendum (commit a14b749) and this record.
- R-1 execution has NOT been approved. Approval A remains outstanding.
