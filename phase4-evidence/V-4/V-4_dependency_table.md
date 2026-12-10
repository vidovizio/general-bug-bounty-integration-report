V-4 — Dependency sweep (Phase 4, 2026-12-10). Versions verified by direct read of
node_modules/<pkg>/package.json in the running build.
| Component | Bundled version | Advisory / status determination | Row classification |
|---|---|---|---|
| sanitize-html | 1.4.2 | CVE-2016-1000237 / GHSA-3j7m-hmh3-9jmp (XSS, fixed 1.4.3); also named in the app's own knownVulnerableComponents() list | Known-vulnerable & reachable (finding — see V-1/V-2) |
| express-jwt | 0.1.3 | Named (with this exact version) in the app's own knownVulnerableComponents() list; independent CVE match not separately established in this session | Known-vulnerable per the application's own designation; bundled version confirmed |
| libxml2-wasm | 0.7.1 | No advisory determination; it is the XML parser whose configuration enables Category A (XXE) — see X-1 | Not a V-category finding; cross-reference XXE |
| marsdb | 0.6.11 | No advisory determination made in this session | Not a finding |
| pdfkit | 0.11.0 | No advisory determination made in this session | Not a finding |
Rule applied (per plan): an old version alone is not a finding; only row 1 is
reported as a vulnerable-component finding, row 2 as the app-designated second
component. Rows 3-5 carry no claim.
