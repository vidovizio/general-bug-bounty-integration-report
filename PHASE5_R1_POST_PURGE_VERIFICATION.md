# PHASE 5 — R-1 POST-PURGE VERIFICATION RECORD

Date: 2026-12-10. Scope: verify, from a FRESH clone of the public
repository, the state after the approved history purge. No lab contact,
no re-testing.

## Results
| Check | Result |
|---|---|
| Fresh-clone HEAD | `eae809d2e209213ed3f9d13e373e4f67f60d93e4` — matches the GitHub API |
| Branches present | `main` only |
| Old leaking commit object `cfeeb2f…` in fresh clone | **ABSENT** — `git cat-file` returns "could not get object info"; a fresh clone cannot obtain it |
| Exposed values in ANY object of the fresh clone | **0 hits** — `git grep` over all objects for the seeded email, the MD5 hash, and the deluxeToken (values deliberately not reproduced in this record) |
| Seal commit `86918e595ae8f38be07f41e472a247e66ece6f43` | Present in history, hash UNCHANGED (object type commit, appears in `git log`) |
| Sanitized `GET_rest_memories.json` at main | Present; body excerpt is the structural summary |
| Public manifest `PHASE5_R1_PUBLIC_MANIFEST.sha256` | **53/53 OK** in the fresh clone |
| Remediation report with §7 purge addendum | Present at repo root |

## Still open (stated plainly)
- GitHub's servers still resolve the old SHA `cfeeb2f…` when it is
  requested directly (API/raw by-SHA returned the object after the
  purge). The commit is unreachable from every ref and absent from fresh
  clones, but server-side erasure of the dangling object and any caches
  requires a **GitHub Support purge request by the repository owner**.
  A ready-to-send ticket draft accompanies this record
  (`GITHUB_SUPPORT_TICKET_DRAFT.md`); it has NOT been submitted by the
  agent.
- The independent auditor's full re-verification of all 53 public files
  remains theirs to complete; this record is the agent's evidence pack
  for it, not a substitute.
- Approval C remains HELD until the auditor closes both items.
