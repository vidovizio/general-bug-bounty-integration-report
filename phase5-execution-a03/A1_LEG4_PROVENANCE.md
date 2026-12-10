# A-1 LEG 4 PER-REQUEST PROVENANCE — Area-03 (documentation addendum, 2026-12-10)

Links the leg-4 control request and the cross-read request to caller,
order owner, endpoint, auth channel, response file, and status. Built
ONLY from filed artifacts; the limits of what the artifacts prove are
stated explicitly. This addendum changes no verdict.

Filed identity mapping (`a1/setup_accounts.json`, published copy):
researcher **A = uid 28**, basket 8; researcher **B = uid 29**,
basket 9. Filed order ownership (`a1/setup_order.json`):
order `d475-3efa43aa103e567b` is A's order confirmation.

| # | Request | Caller uid | Order owner | Method & endpoint | Auth channel | Response file (this folder) | SHA-256 of published file | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | Control — A reads own order | 28 (A) | A (uid 28) | GET /rest/track-order/d475-3efa43aa103e567b | Bearer header (A's session token) | `a1/leg4_control_A_trackorder_own.json` | `bd7c739225a8a638b748a3c3a1fc72ca71fea5a0ad19c0aa1a665e53f82a98c0` | 200 |
| 2 | Cross-read — B reads A's order | 29 (B) | A (uid 28) | GET /rest/track-order/d475-3efa43aa103e567b | Bearer header (B's session token) | `a1/leg4_cross_B_trackorder_A.json` | `bd7c739225a8a638b748a3c3a1fc72ca71fea5a0ad19c0aa1a665e53f82a98c0` | 200 |

The two response files are byte-identical (same SHA-256): B received
exactly the order record A received. That identity is the substance of
the leg-4 result and was already the basis of the filed verdict, which
is unchanged.

**Explicit limitation — caller attribution.** The published response
files record the endpoint, status, and the returned order record; they
do NOT themselves carry the caller's identity or token. The caller
attribution above rests on: (a) the filed setup mapping
(`setup_accounts.json`, `setup_order.json`), and (b) the execution
driver that issued the two requests with A's and B's session tokens
respectively — held in local evidence
(`~/workspace/security-lab/phase5/execution-a03/`, covered by the local
evidence manifest, 23/23 at execution time) but not published. On the
published artifacts alone, caller identity is therefore supported by
the setup files and the response content, not independently provable
from the two response files in isolation. Nothing stronger is claimed.

**Manifest note for this folder.** The legacy `EVIDENCE_MANIFEST.sha256`
in this folder is the LOCAL evidence manifest: it covers the local
originals (including the unpublished driver script) and does not verify
against the sanitized published copies. Public verification for this
folder is provided by `PUBLIC_MANIFEST.sha256` (added with this
addendum, computed over the published copies). The legacy file is
retained for provenance, not deleted.
