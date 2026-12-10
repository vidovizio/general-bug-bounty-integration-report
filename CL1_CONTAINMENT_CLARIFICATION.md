# CL-1 CONTAINMENT — CLARIFICATION REPORT (no changes made)

Prepared 2026-12-10 in response to the user's clarification request. No
file was changed, no process restarted, no test request sent. The patch
plan from the previous report is NOT applied.

## 1. Proof that build/app.js loads the build/server.js that would be patched
`build/app.js` (the running process's entry, `node build/app.js`, PID 2501)
contains, in its `app()` function:

```js
const server = await Promise.resolve().then(() => __importStar(require('./server')));
await server.start();
```

`require('./server')` from `build/app.js` resolves to `build/server.js`,
and `server.start()` is the function containing line 745,
`server.listen(port, () => { … })`. The patched line is therefore exactly
the listen call the running process executes. There is no other listen
call in the entry path.

## 2. Impact of the patch on the R-1 oracle hashes — stated precisely
- The Approval P seal (commit `86918e5`, manifest
  `PHASE5_SEAL_MANIFEST.md`) hashed **the 13 case files only**. The lab
  build was NOT hashed by the seal, and `build/server.js` is not a sealed
  file. Patching it therefore does **not** break the seal, and this report
  does not modify or re-seal case R-1 (or any case).
- AREA-01 (R-1) requires every oracle file's SHA-256 to be recorded in the
  block evidence before extraction and compared against a sealing-time
  value, stopping on mismatch. **No sealing-time hash of the lab build
  exists** — so at R-1 execution the pin would be established then, from
  whatever build is present.
- The real impact is a **documented deviation**: with the patch applied,
  R-1's oracle is the containment-patched build, not pristine v20.5.0.
  Pristine anchor, recorded now before any change:
  `build/server.js` SHA-256 =
  `c60d8a75c6748c52e51e702d9eefd4610750d6b6ecebee04b6226cdd07f79601`.
- Substantively, the patch touches only the `listen()` call — it adds,
  removes, and alters **zero** route registrations, which is provable at
  R-1 time by the one-line diff plus the extraction itself. The deviation
  is documentary, and R-1's evidence would carry: pristine hash (above),
  patched hash, and the full diff.
- The user's alternative remains open: revert the patch before any R-1
  execution so R-1 runs against the pristine build (accepting the wildcard
  bind during live blocks). That choice belongs to the Approval A stage,
  not to this containment.

## 3. Complete rollback procedure
1. Stop the restarted process: `kill <new PID>`; confirm the port is free
   (`ss -tlnp` shows no :3000 listener). If it does not stop, `kill -9
   <new PID>` and re-confirm.
2. Restore the original file from the backup (location per §4):
   `cp <backup>/server.js.pre-containment build/server.js`.
3. Verify restoration by hash: `sha256sum build/server.js` must equal the
   pre-patch anchor `c60d8a75c6748c52e51e702d9eefd4610750d6b6ecebee04b6226cdd07f79601`.
   Any other value = rollback incomplete; do not start the process.
4. Relaunch exactly as the original: detached `node build/app.js` from the
   install directory (same command and cwd as PID 2501).
5. Verify the rollback state: listener back on `*:3000`, HTTP 200 via
   loopback, startup log shows the normal seed completion.
- **Honest limit — the previous PROCESS state cannot be restored.**
  `build/server.js` line ~738 runs `sequelize.sync({ force: true })` plus
  the data creator on EVERY start: the database is dropped and re-seeded
  by the application's own code at each launch. The rollback restart
  therefore re-seeds too. Rollback restores the original FILE and the
  original BIND BEHAVIOR — it cannot restore the pre-restart accounts,
  tracker state, or DB contents, and no backup of the DB file changes
  that (a restored DB file would be wiped by the same `force: true` sync
  at startup). The current instance's data is lost at the FIRST restart,
  whichever direction it is. This is a property of the application, not of
  the procedure.

## 4. Backup placement — outside the install tree (confirmed plan)
The backup will NOT be placed anywhere under
`juice-shop_20.5.0/` (neither in `build/` nor in the install root).
Planned location: `~/workspace/security-lab/containment-backup/server.js.pre-containment`,
with its SHA-256 recorded in the containment evidence. Reason: R-1's
oracle-completeness preflight searches the ENTIRE build tree for route
registrations; a backup copy of server.js inside the tree would be swept
into that search and could double-count every registration. Outside the
install tree, the backup cannot interfere with R-1's source inventory.

## 5. Is there a safer no-patch mechanism? — examined, none qualifies
- **Configuration:** all shipped configs (`config/*.yml`) set only
  `server.port`. The code path is `const port = process.env.PORT ??
  config.get('server.port')` followed by `server.listen(port, cb)` — no
  host parameter is read from config or environment anywhere. There is no
  HOST equivalent to the PORT override.
- **Environment variable:** PORT can move the port; nothing can set the
  bind address. Ruled out by the code above.
- **Runtime preload shim** (`NODE_OPTIONS=-r shim.js` monkey-patching
  `net.Server.prototype.listen`): touches no file, but replaces a
  reviewable one-line diff with invisible runtime behavior, changes the
  launch command, and can misfire on other listeners. Judged LESS safe
  and less auditable than the patch.
- **Loopback reverse proxy:** leaves the wildcard listener alive behind
  the proxy — fails the containment requirement itself.
- **Firewall / network rules:** excluded by the user's own bounds for
  this task.
- Conclusion: the one-line patch to a LAB BUILD file (not a sealed case
  file) remains the safest available mechanism, with the §2 disclosure
  carried into R-1's evidence.

## 6. Restart impact report (complete)
- **Database:** fully re-seeded on ANY restart (code-proven:
  `sequelize.sync({ force: true })` + data creator at startup). The
  current `data/juiceshop.sqlite` (278,528 bytes) is recreated.
- **Accounts:** all current-instance accounts are deleted — the Phase 4
  researcher accounts (phase4a/phase4b) and every seeded account return
  to factory seed state. Phase 3 accounts already died at the Phase 4
  restart.
- **Tracker:** challenge progress resets to 0/118; the Phase 4 solves
  (5) disappear from the tracker.
- **Evidence:** Phase 3, Phase 4, and Phase 5 evidence is FILE-based
  (archived, hashed, and published) and is **not** affected by a restart.
  Nothing in the sealed case files or the execution-B artifacts depends
  on the live database.
- **Availability:** ~35 s startup gap with no listener on :3000.
- **Irreversibility:** per §3, the data loss happens at the first restart
  in either direction and cannot be undone afterward.

## Recommendation
Proceed with the containment exactly as clarified — one-line patch,
backup outside the install tree, pristine hash anchor `c60d8a75…`
recorded, diff + patched hash filed as containment evidence, restart,
verify `127.0.0.1:3000`-only + HTTP 200 — **when the user approves**.
The cost is fixed and known: the current lab instance's data (already
residue of Phase 4) is destroyed by the restart itself, and R-1 later
carries a one-line documented deviation in its oracle. If preserving a
pristine oracle matters more than closing the wildcard bind now, the
equally valid choice is to defer the patch until after the live blocks
and accept the bind in the interim — that trade-off is the user's.

Status: awaiting the user's approval. Nothing has been changed.
