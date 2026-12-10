# R-1 ORACLE CHANGE ADDENDUM (documentation only — PROPOSAL, not an approval)

Created 2026-12-10 after the CL-1 containment. This addendum is a NEW
document. It does not modify case R-1, any of the 13 sealed case files, or
the seal manifest (commit `86918e5`), and it does not re-seal anything.
It records that the lab build changed, and PROPOSES how R-1's oracle
should be treated. The proposal takes effect only if the user formally
approves it; until then **R-1 remains HELD**.

## 1. What changed, and why
- Reason: CL-1 (Phase 5 Approval B, STATIC) found the lab process binding
  `*:3000` (all interfaces) while every sealed case file treats the lab as
  a loopback target. The user approved a containment: make the lab bind
  loopback only.
- The application offers no configuration or environment mechanism for the
  bind address (`server.listen(port, cb)` reads only the port), so the
  containment is a one-line patch to the lab build file `build/server.js`,
  line 745:

```diff
745c745
<     server.listen(port, () => {
---
>     server.listen(port, '127.0.0.1', () => {
```

- Pristine `build/server.js` SHA-256:
  `c60d8a75c6748c52e51e702d9eefd4610750d6b6ecebee04b6226cdd07f79601`
- Patched `build/server.js` SHA-256:
  `46b5c832e740a4b4b9b0902d6009ae163ad491b3196278fe88ac0d872c664235`
- Pristine backup (outside the install tree, so R-1's build-tree search
  can never sweep it in):
  `~/workspace/security-lab/containment-backup/server.js.pre-containment`
  (hash-verified identical to pristine), with hash records
  `server.js.pristine.sha256` / `server.js.patched.sha256` beside it.
- Verification after the change (containment report, commit `a5d2b7b`):
  the only listener is `127.0.0.1:3000`; HTTP on loopback returns 200.

## 2. Static evidence — separated by what it proves

### (a) Sameness of route registrations
The full-file `diff` between the pristine backup and the patched file
outputs exactly the one line above. A complete diff is byte-level proof
that **every other line of `build/server.js` is identical** — including
every route registration it contains. No registration was added, removed,
moved, or edited in this file.
Required at R-1 execution (per the sealed case design): re-run the
oracle-completeness preflight on the patched build, extract registrations
from the union of sources, and — as the addendum's own check — confirm
the extracted registration set from `build/server.js` matches what the
pristine file yields (the backup is available for a side-by-side
extraction comparison without touching the running build).

### (b) Sameness of middleware and handlers
The same full-file diff covers middleware wiring inside `build/server.js`
(`app.use(...)` chain, auth guards, error handlers): all byte-identical.
All OTHER oracle files (module routers such as
`build/routes/dataErasure.js`, handlers under `build/routes/`, libraries
under `build/lib/`) were never touched by the containment — the patch
command edited exactly one line of exactly one file, and the patched
file's hash plus the diff account for the whole change. At R-1 execution,
each oracle file is hash-pinned per the sealed procedure; every file
except `build/server.js` must hash to its pristine v20.5.0 value, and
`build/server.js` must hash to the patched value recorded here.

### (c) The bind-address change itself
Proven by three independent records: the one-line diff (source level),
the patched file's SHA-256 (file level), and the post-change listener
observation — `ss` shows `127.0.0.1:3000` as the only listener with HTTP
200 on loopback (runtime level, containment report commit `a5d2b7b`).

### (d) Limitations — what is NOT proven
- The diff proves the SOURCE of registrations/middleware/handlers is
  unchanged; it does not by itself prove runtime behavior is identical in
  every respect — the listen call's callback and startup sequence are the
  same code, but no behavioral equivalence test has been run, and none is
  claimed.
- Only `build/server.js` was diffed as a whole. The claim "no other build
  file changed" rests on the containment procedure (a single targeted
  `sed` on one line of one file) plus the R-1 execution-time hash pins,
  which will verify every oracle file then. Until those pins are recorded
  under an Approval A block, (b)'s per-file half is procedural, not yet
  evidenced file-by-file.
- This addendum does not prove the patched build is "the same as"
  OWASP Juice Shop v20.5.0. It is not — see §3.

## 3. Proposed R-1 oracle (PROPOSAL — requires formal user approval)
- Proposed oracle definition: the registration union of the
  **containment build** — pristine v20.5.0 with exactly the one-line
  listen patch documented above — pinned at R-1 execution by per-file
  SHA-256, with `build/server.js` expected at `46b5c832…` and every other
  oracle file expected at its pristine value.
- **Validity boundary (binding wording for any future R-1 result):**
  R-1 results obtained under this oracle are valid **for the containment
  build only**. They must never be reported as results on, or identical
  to, the pristine OWASP Juice Shop v20.5.0 build. Any R-1 report must
  cite this addendum, both hashes, and the one-line diff.
- If the user does not approve this proposal, the alternatives are:
  (i) revert the patch (rollback per the clarification report) and run
  R-1 against the pristine build, accepting the wildcard bind during the
  live blocks; or (ii) keep R-1 held. The addendum itself chooses nothing.

## 4. Status
Documentation only. No case file, manifest, skill, or configuration was
changed; no request, scan, restart, or test was performed for this
addendum. Awaiting the user's audit and formal decision on the proposed
oracle before any further action.
