# PHASE 5 — PROVENANCE ADDENDUM (documentation only, 2026-12-10)

Prepared on the auditor's instruction. Documentation work only: no new
LIVE testing, no lab restart, no sealed case changed, **no verdict
changed**. Approval C remains HELD; J-4, E-3, and GitHub Support ticket
#5126879 remain at their own gates.

## Added artifacts

1. **`phase5-execution-a04/J1_REQUEST_PROVENANCE.md`** — per-request
   provenance for J-1: each control and alg=none response file linked
   to account uid 31 (proven by the response bodies themselves),
   endpoint + method, auth channel (cookie for whoami, Bearer for
   basket), `alg` header value, signature-segment length, published
   file SHA-256, and response status.
   - Honest gaps, stated in the file: the ORIGINAL token's signature
     length is **not recorded** in any artifact (the token was never
     filed; only its header/claims structure was) and is not
     reconstructed. The alg=none length is **0 by construction**, as
     designed in the sealed case and recorded in the results report.
   - Filed observation: control and alg=none response files are
     byte-identical in pairs — the hashes in the provenance table show
     it directly.
2. **`phase5-execution-a03/A1_LEG4_PROVENANCE.md`** — per-request
   provenance for A-1 leg 4: control (A, uid 28) and cross-read
   (B, uid 29) against A's order, with endpoint, Bearer channel,
   response files + SHA-256 (byte-identical), and status 200.
   - **Explicit limitation, stated in the file:** the published
     response files do not themselves carry caller identity; the
     attribution rests on the filed setup mapping plus the execution
     driver held in local evidence (not published). Nothing stronger
     is claimed.

## Manifest defect found and corrected

While preparing this addendum it was verified that Area-03's legacy
`EVIDENCE_MANIFEST.sha256` is the LOCAL evidence manifest: it does not
verify against the sanitized published copies (it covers local
originals, including the unpublished driver). It is retained for
provenance and now superseded for public verification by a new
**`phase5-execution-a03/PUBLIC_MANIFEST.sha256`** (23 files, computed
over the published copies, verified OK). Area-04's PUBLIC_MANIFEST was
regenerated to include the new provenance file (16 files, verified OK).

## Requested next step

Independent re-audit of the two provenance files and the updated/new
manifests (Area-04: 16 files; Area-03: 23 files) against the published
repository, at the auditor's convenience. This addendum asserts only
that the files above were added and the manifests verify locally at
commit time; independent confirmation is the auditor's step, and
Approval C is not requested by this document.
