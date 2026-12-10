# PHASE 5 — R-1 EVIDENCE REMEDIATION REPORT

Date: 2026-12-10. Trigger: independent audit found seeded user data in the
published `phase5-execution-r1/verify/GET_rest_memories.json`.
**Publication of further Phase 5 evidence is HALTED until the independent
re-audit passes.** No request was repeated, no route re-tested, no lab
restart, no sealed file or seal manifest touched.

## 1. What was exposed, and where
Exactly ONE published file carried real secret values:
- `phase5-execution-r1/verify/GET_rest_memories.json` (commit `cfeeb2f`):
  the `/rest/memories` response embeds a full seeded USER record inside
  each memory's `User` object. The 600-character excerpt contained a
  seeded account's **email address, MD5 password hash, and a live
  deluxeToken**. Root cause: my pre-publication sanitization masked
  researcher emails and scanned for JWT patterns, but did not scan for
  hash/token fields inside nested response objects. That was my error.

## 2. Full audit of all 52 published verify files (+ ROUTE_MAP.md)
Every published R-1 file was scanned for: emails/identities, passwords
and password hashes (bcrypt/MD5 forms), tokens and deluxeTokens, JWTs,
TOTP secrets and setup tokens, API keys, cookie/session values — in both
raw and JSON-escaped forms. The scan was then extended to the ENTIRE
published tree (Phase 3/4/5 artifacts). Results:
- `GET_rest_memories.json` — REAL EXPOSURE (above). **Sanitized.**
- `GET_rest_2fa_status.json` — the researcher's own TOTP setup secret +
  setup token were caught and redacted BEFORE publication (verified
  again now: values are `[REDACTED-…]` placeholders; a pattern scan hits
  only the field names).
- `GET_api_Users_id.json` — flagged by field name only: the researcher's
  own record shows `"deluxeToken":""` (empty). No secret present.
- `GET_rest_admin_application-configuration.json` — contains
  `donotreply@owasp-juice.shop`, a fictional address in the app's own
  public configuration on its joke domain. Not personal data; retained.
- `GET_.well-known_security.txt.json` / `GET_security.txt.json` — the
  contact address that security.txt exists to publish. Public by design;
  retained.
- Phase 4 evidence files (`register_userA/B`, C-2/C-4 user records) —
  re-scanned: emails were already masked, deluxeToken fields are empty,
  **no bcrypt hashes and no JWTs are present** anywhere in the published
  tree (verified by the value-aware rescan, which now returns clean).

## 3. Sanitization applied
- `GET_rest_memories.json` (published copy AND the local evidence copy):
  the body excerpt is replaced with a structural summary — HTTP status,
  response shape, field names — with ALL seeded-account values removed.
  The summary still proves the route exists and what it returns; the
  unabridged original remains only in the local evidence, never published.
- New public manifest: `PHASE5_R1_PUBLIC_MANIFEST.sha256` — 53 entries
  (52 verify files + ROUTE_MAP.md), **53/53 verified** after sanitization.
- Post-sanitization value-aware rescan of the whole published tree:
  **clean** (no hash values, no non-empty tokens, no JWTs, no secrets).

## 4. Are the exposed values still usable? (assessment)
- The values belong to a SEEDED account of the training application
  itself. The seed dataset — including that account's password — is
  published in the application's own open-source code (datacreator), so
  the MD5 hash discloses nothing beyond what the source already makes
  public; MD5 of a known seed password is not a new capability.
- The deluxeToken is valid only inside this lab instance. The lab is
  loopback-contained (127.0.0.1 only, per CL-1 containment) and its
  database is wiped and re-seeded on every start (`sync({force:true})`),
  which regenerates seed tokens; no external system accepts these values.
- Researcher-owned accounts: NOT exposed. Account A's session token was
  redacted before publication, its password exists in no published file,
  and its record shows an empty deluxeToken. **No rotation is required,
  and none was performed** (rotation is scoped to researcher-owned
  accounts; seed accounts are the target's own fixtures, and altering
  them would change the target — out of bounds).
- Residual risk is therefore confined to the GitHub-history copy (§5),
  not to any live system.

## 5. Git history status — action required from the user
- The sanitizing commit removes the values from the LATEST tree only.
  **The unsanitized file remains in this repository's history** (commit
  `cfeeb2f`) and stays downloadable by anyone with repo access until the
  history is rewritten. Deleting the file in a new commit does NOT fix
  this.
- Recommendations (NOT executed — both need the user's explicit
  approval):
  1. **Make the repository private temporarily** (the repo is currently
     public, and it exists so the user can share links with ChatGPT —
     going private breaks those links until it is public again; that
     trade-off is the user's call).
  2. **Rewrite history** to purge the blob (git filter-repo / BFG on
     `GET_rest_memories.json`), then force-push. This changes commit
     hashes for `cfeeb2f` and everything after it — including the R-1
     results commit referenced in earlier reports. The seal commit
     `86918e5` predates the exposure and is NOT affected (the exposed file
     first appears in `cfeeb2f`).
- No force-push or history rewrite has been performed.

## 6. Status
- Current published tree: sanitized, manifest-verified 53/53, rescan
  clean.
- Git history: NOT yet cleaned — awaiting the user's decision on §5.
- Approval C is NOT complete and must not be stated as such: the final
  re-grade waits until the independent re-audit confirms all public
  evidence is safe (and, if the user orders it, history is purged).

## 7. History purge — EXECUTED 2026-12-10 (user approval: "Gas")
- Repo set PRIVATE before the purge; local mirror backup taken first
  (`repo-backup-pre-purge`, HEAD 786f56a) and retained locally.
- `git filter-repo --invert-paths` removed
  `phase5-execution-r1/verify/GET_rest_memories.json` from ALL history;
  the sanitized file was then re-added in a fresh commit (identical
  bytes; the §3 manifest stays valid — 53/53 re-verified post-purge).
- Verified in the rewritten history: `git grep` across ALL objects for
  the exposed email, MD5 hash, and deluxeToken returns NOTHING.
- Hash changes: R-1 results commit cfeeb2f → 9b679ae; remediation commit
  786f56a → ddd1081; re-add commit e41b433 is the new main HEAD. Commits
  up to and including the SEAL (86918e5) are UNCHANGED.
- Force-pushed and re-verified on GitHub (authenticated API): main =
  e41b433, the file at main is the sanitized blob, seal commit intact.
- HONEST LIMIT: the old commit object cfeeb2f is no longer reachable
  from any ref and cannot be obtained from a fresh clone, but GitHub's
  API still resolves its SHA — GitHub retains unreachable objects until
  its own garbage collection. Permanent erasure from GitHub storage
  requires a GitHub Support purge request, which has NOT been filed.
  Anyone who downloaded the file while the repo was public may also
  retain a copy; that cannot be undone.
- Repo visibility restored to PUBLIC after verification.

## 8. Chronology clarification (auditor's note, 2026-12-10)
§7 named `e41b433` as the HEAD "after the purge" — that was the HEAD at
the moment the purge + re-add completed. The §7 addendum itself was then
committed on top, producing `eae809d`, which is the current main HEAD.
Chronology: `9b679ae` (rewritten R-1 results) → `ddd1081` (rewritten
remediation) → `e41b433` (sanitized file re-added; HEAD immediately
after purge) → `eae809d` (§7 addendum commit; current HEAD at the time
of the post-purge verification). No content discrepancy — only the
narration order needed this note.
