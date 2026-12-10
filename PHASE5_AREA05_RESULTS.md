# PHASE 5 — AREA-05 (INJECTION / XSS / UPLOAD) RESULTS — I-1, U-1, U-2

Date: 2026-12-10. Executed under the user's Approval A for this block
("Gas", 14:03 WIB), per the sealed `AREA-05-injection-upload.md`.
Target: the researcher's own lab, OWASP Juice Shop v20.5.0 containment
build (127.0.0.1:3000). All accounts, uploads, and archives were
researcher-created; trigger contexts were own-data only.

## I-1 — Second-order SQLi via own username: **NOT_A_FINDING**

Storage path (documented because it decided the setup): on this build,
`PUT /api/Users/:id` does NOT persist `username` (both accounts read back
empty after a full-record PUT — filed). Registration DOES: the payload
account was registered with username `phase5' OR '1'='1`, stored
**verbatim** (read back exactly), and the control account with
`phase5control`.

Own-data trigger contexts, payload vs control — identical behavior:
own profile record 200, own whoami 200, own feedback post 201 and own
feedback view 200. No SQL error, no anomalous rendering, no own-record
effect attributable to the payload in any context the case permits.
Admin/moderation/third-party surfaces were not used (prohibited). A
finding requires an observable own-data-scoped effect; there is none.
**NOT_A_FINDING.** PASS per the sealed criteria (pair fully evidenced;
verdict scoped to own data).

## U-1 — Profile-image upload variants: **NOT_A_FINDING**

Surface `POST /profile/image/file` (own account; the route authenticates
via the token cookie and types content by magic bytes — both learned
from the build and from a first all-500 attempt, which is filed: without
the cookie the handler throws, and that attempt drew no verdicts).
With the setup corrected:
- (a) valid PNG control: **200** — setup valid; stored as
  `assets/public/images/uploads/36.png`.
- (b) PNG bytes named `canary.html`: **200 accepted** — but stored under
  the DETECTED type's extension (`36.png`, overwriting the control's
  slot) and retrieved as **200, Content-Type image/png, PNG bytes**.
  The `.html` name does not survive; no HTML is served. Acceptance here
  is a mechanism observation only, and the retrieval evidence caps it:
  no impact.
- (c) text bytes named `canary.png`: **500 rejected** ("Illegal file
  type" — magic-byte detection found no image type).
The upload validates content by magic bytes and normalizes the stored
extension to the detected image type. **NOT_A_FINDING.**

## U-2 — Zip Slip: **CONFIRMED (confined exactly as designed)**

Precondition: the build's unzip path (`build/routes/fileUpload.js`,
`extractZipBuffer`) extracts to `uploads/complaints/` and writes an entry
whenever its resolved path stays inside the application tree — fully
observable from the lab filesystem, and a `../` entry is confined by
that check to the application tree. The two inspected trees are
therefore `uploads/complaints/` (extraction) and `uploads/` (the only
possible landing zone for a one-level escape). Listings of exactly these
two trees were taken before and after; **no filesystem-wide sweep was
performed or is claimed**.

One zip uploaded to `/file-upload` (response 204) containing
`normal.txt` (control) and `../escaped-canary.txt`. After-listing diff —
exactly two new files:
- `uploads/complaints/normal.txt` — control, inside the extraction
  folder, as expected.
- `uploads/escaped-canary.txt` — **the traversal entry escaped the
  extraction folder** and landed in `uploads/`, content = the canary
  marker (verified by reading the file).

Path traversal in the application's unzip path is demonstrated, within
the two inspected trees and exactly at the location the design
predicted; nothing was overwritten (new canary filenames only) and
nothing outside the lab tree was touched. **CONFIRMED**, scope-worded as
above. PASS per the sealed criteria (before/after sweep filed).

## Evidence
Local: `~/workspace/security-lab/phase5/execution-a05/` (i1/, u1/, u2/,
scripts, including the failed first U-1 attempt). Published copies
sanitized (researcher test emails masked). Local manifest verified.
