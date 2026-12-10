# CL-1 CONTAINMENT — BEFORE/AFTER REPORT (applied under the user's approval)

Executed 2026-12-10 under "SETUJU CL-1 CONTAINMENT". Scope was exactly the
approved procedure; no Phase 5 LIVE testing, no sealed-file or manifest
change, no other action.

## Before state
- CL-1 finding (Approval B evidence): the lab process (PID 2501, started in
  Phase 4) was the VM's only listener, bound to `*:3000` (all interfaces).
- At containment start, PID 2501 was **already gone**: the VM had cycled
  (an unrelated workload's processes date from 12:12) and the detached lab
  process did not survive — the known behavior for this setup. Port 3000
  was free and HTTP returned nothing. Nothing in this task stopped it;
  the first containment command was read-only (ss/curl).
- Pristine file: `build/server.js` SHA-256 =
  `c60d8a75c6748c52e51e702d9eefd4610750d6b6ecebee04b6226cdd07f79601`
  (matches the anchor recorded in the clarification report).

## Backup
- Location (outside the install tree, per plan):
  `~/workspace/security-lab/containment-backup/server.js.pre-containment`
- Backup SHA-256 verified identical to pristine:
  `c60d8a75c6748c52e51e702d9eefd4610750d6b6ecebee04b6226cdd07f79601`
- Hash records kept beside it: `server.js.pristine.sha256`,
  `server.js.patched.sha256`.

## The patch (exactly one line)
```diff
745c745
<     server.listen(port, () => {
---
>     server.listen(port, '127.0.0.1', () => {
```
- Patched `build/server.js` SHA-256 =
  `46b5c832e740a4b4b9b0902d6009ae163ad491b3196278fe88ac0d872c664235`
- No route registration, handler, or other logic is touched by this diff.

## Start and verification (after)
- Started detached with the original command (`node build/app.js`, same
  cwd), new PID **2416**. Startup took longer than the usual ~35 s (a
  co-resident workload was consuming the VM's CPU); the log records
  `Server listening on port 3000`.
- Listener verification (`ss -tlnp`): exactly one listener —
  `127.0.0.1:3000` (pid 2416). **No wildcard listener exists.**
- HTTP verification: `curl http://127.0.0.1:3000/` → **200**.

## Restart impact (as predicted in the clarification)
- The start re-seeded the database (`sequelize.sync({ force: true })`):
  the current instance is a fresh seed — accounts and tracker at factory
  state (0/118). The previous instance's data had already been lost with
  its process; the re-seed is inherent to any start of this build.
- All Phase 3/4/5 evidence is file-based and unaffected.

## Standing consequences (per the user's instruction)
- **R-1 is NOT claimed against the pristine oracle.** The build now
  deviates from v20.5.0 by the one documented line above (patched hash
  `46b5c832…` vs pristine `c60d8a75…`). R-1 remains HELD until a formal
  user decision on the oracle change; the sealed case files and the seal
  manifest are untouched.
- This approval was containment only — not Approval A, B, C, or J-4.
- Rollback remains available exactly as documented in the clarification
  report (restore backup → verify `c60d8a75…` → relaunch → verify).
