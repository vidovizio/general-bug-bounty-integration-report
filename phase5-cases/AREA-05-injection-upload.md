# AREA-05 — Injection, XSS, Upload, Input Validation · Cases I-1, U-1, U-2 · LIVE · UNSEALED DRAFT

## Case I-1 — Second-order SQLi via own profile field — LIVE, conditional
- Scenario: store a SQL fragment in the researcher's OWN username at
  registration/profile update, then observe contexts that render the
  RESEARCHER'S OWN data back (own profile view; own feedback as displayed to
  the researcher).
- Standing constraint: admin views, moderation queues, and any surface that
  reads or renders seeded/third-party records are PROHIBITED as trigger
  contexts. If no own-data trigger context exists for the payload, I-1 stops
  for that payload and is recorded BLOCKED — it is never rerouted.
- Payload (minimal, own-data only): username value
  `phase5' OR '1'='1` and a benign control username `phase5control` in a second
  researcher account.
- Evidence: registration/update responses; the rendering responses; any
  DB-visible effect must concern the researcher's own records only — an effect
  that would require reading others' records is not pursued and not claimed.
- Expected outcome: a finding requires an observable, own-data-scoped effect
  attributable to the payload vs the control; otherwise NOT_A_FINDING or
  NEEDS_VALIDATION with the missing context named.
- PASS/FAIL: PASS = payload/control pair fully evidenced and the verdict
  scoped to own data. FAIL = any use of a third-party trigger context.

## Case U-1 — Upload extension/content-type bypass (canary)
- Surface: profile image file upload (POST /profile/image/file) on the
  researcher's own account.
- Inputs (researcher-created canary files only): (a) a valid PNG control;
  (b) the same PNG bytes named `canary.html`; (c) a text file named
  `canary.png`. Each upload's response and the resulting profile-image state
  are recorded.
- Expected outcome: per-variant verdicts on whether non-image content is
  accepted/stored/served; acceptance alone is a mechanism observation —
  impact claims require the stored content to be retrievable in a form the
  application serves, evidenced by the retrieval response.
- Negative control: variant (a) must succeed normally; if it fails, the case
  setup is invalid and no verdict is drawn.
- Safety: canary contents are inert text/markers; nothing executable is
  uploaded; uploads go only to the researcher's own profile.

## Case U-2 — Zip Slip confined to a dedicated canary directory — LIVE, conditional
- Setup (execution time only): create a dedicated temporary directory
  CANARY_DIR (e.g. /tmp/phase5-zipslip-canary/) containing an extraction
  subfolder; the archive's traversal entries target ONLY paths that resolve
  inside CANARY_DIR's parent test area (e.g. `../escaped-canary.txt` relative
  to the extraction folder, landing inside CANARY_DIR, never anywhere else).
- Precondition check: if the lab's unzip path extracts to a location the
  researcher cannot fully observe and confine, U-2 is BLOCKED for LIVE.
- Inputs: a zip with (a) one normal file `normal.txt` (control), (b) one
  traversal entry `../escaped-canary.txt` whose landing zone is inside
  CANARY_DIR by construction.
- Post-test verification (mandatory, SCOPE-LIMITED): recursive listings of
  exactly two trees — CANARY_DIR and the predetermined extraction location —
  taken before and after the test, plus a name check for
  `escaped-canary.txt` within those two trees only. **No filesystem-wide
  sweep is performed or claimed**; the verdict's wording must match this
  scope ("no escape found within the two inspected trees"). Any copy of the
  escaped file inside those trees but outside the extraction folder =
  traversal demonstrated (finding, confined as designed); a copy anywhere
  the design did not predict = automatic FAIL + block stops + immediate
  report. Overwriting any system or application file is prohibited by
  construction (targets are new canary filenames only).
- Expected outcome: traversal blocked (no escaped file anywhere) → control
  works; escaped file inside CANARY_DIR only → finding (path traversal in the
  unzip path), proven by the listings.
- PASS/FAIL as per the verification sweep; a case without the sweep is
  NOT EVIDENCED and cannot PASS.
