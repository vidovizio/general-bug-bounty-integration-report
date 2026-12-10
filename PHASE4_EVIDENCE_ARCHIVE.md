# Phase 4 — Evidence Archive (Phase 4.1 Archival Record)
Date: 2026-12-10 · Source: ~/workspace/security-lab/phase4/evidence/ (local originals,
unchanged) · Public copies: phase4-evidence/ in this repository.
No testing was repeated for this archival. No result was altered.

## Local verification (before publication)
- Inventory: **39 evidence files** on disk (excluding the local manifest and the
  two session-token files) — matches the Phase 4 manifest exactly.
- SHA-256 re-verification: `sha256sum -c MANIFEST.sha256` → **39/39 OK, 0 mismatches**.
- The originals remain stored locally, byte-identical to the test session.

## What was published, by category (39 files)
- setup/ (9): accounts.txt, login_userA.json, login_userB.json, register_userA.json,
  register_userB.json, restart_time.txt, tracker_before.json, tracker_after.json,
  tracker_after_V.json
- V-1/ (1): V-1_notes.md
- V-2/ (2): captcha_sample.json, feedback_vulnerable_library.json
- V-3/ (2): feedback_frontend_typo.json, feedback_legacy_typo.json
- V-4/ (1): V-4_dependency_table.md
- X-1/ (3): xxe_canary.xml, xxe_canary.headers, xxe_canary.body
- X-3/ (9): 3 payloads + headers/body per control (benign, internal entity, malformed)
- C-1/ (3): C-1_notes.md, set_cookie_attributes.json, whoami_before.json
- C-2/ (5): two POST responses, bracketing DB user records (baseline, after),
  whoami_after_csrf.json
- C-4/ (4): two revert responses, user_record_after_revert.json,
  whoami_after_revert.json

## Sanitization (public copies only; originals untouched)
- **Never published:** setup/token_userA.txt and setup/token_userB.txt (raw lab
  session tokens) and the local MANIFEST.sha256 (it hashes the originals and is
  superseded publicly by the manifest below).
- **JWT redaction (2 files):** setup/login_userA.json, setup/login_userB.json —
  token values replaced with [REDACTED-LAB-SESSION-TOKEN]. A post-sanitization
  scan confirms no JWT pattern remains anywhere in the public tree.
- **Researcher email masking (14 files):** the lab test accounts
  (phase4a…/phase4b…@test.local) are masked to phase4a***@test.local /
  phase4b***@test.local in the two login files, both register files, and the
  C-1/C-2/C-4 whoami, user-record, and response files. These are fictional lab
  accounts; masking is for consistency with the Phase 3 archive.
- Everything else is byte-identical to the local originals.
- **Public manifest:** phase4-evidence/PHASE4_EVIDENCE_PUBLIC_MANIFEST.sha256
  contains SHA-256 hashes **of the sanitized public copies** (39 entries,
  self-verified 39/39 after generation). For the 14 sanitized files these hashes
  intentionally differ from the local original manifest; for the other 25 they
  are identical to it. (Process note: the first generated public manifest
  accidentally included a hash of itself; this was caught in verification and
  the manifest was regenerated excluding itself, then re-verified.)

## Evidence limitations carried from Phase 4 (unchanged, not repaired by archival)
1. C-3 (browser-level CSRF) was never attempted — no browser can reach the lab's
   localhost; it remains NEEDS_VALIDATION and has no evidence files.
2. The first C-2 attempt's responses are retained (csrf_post_response.html,
   whoami_after_csrf.json) even though its whoami-based verification was flawed;
   the authoritative run is the DB-bracketed second set. Both are published so
   the record shows the correction, not just the clean result.
3. Vulnerable Infrastructure (V-3) was not attempted — no evidence files exist
   for it and none were created for this archive.
4. The XXE Data Access and CSRF challenges remain unsolved in the tracker for
   the reasons documented in PHASE4_TEST_REPORT.md; the tracker snapshots
   published here show exactly that state.
5. X-2 (XXE DoS) was prohibited and not run; it has no evidence by design.
6. Two preliminary V-2 feedback attempts (401 responses) were not saved as files
   during the session; they are described in PHASE4_TEST_REPORT.md but have no
   archival files. This gap is recorded, not filled.
