V-1 — sanitize-html identification (Phase 4, 2026-12-10)
- Declared: package.json dependencies: "sanitize-html": "1.4.2" (exact pin)
- Bundled: node_modules/sanitize-html/package.json version = 1.4.2 (verified by direct read)
- Reachability: referenced by build/routes/verify.js (application code path)
- Advisory match: CVE-2016-1000237 / GHSA-3j7m-hmh3-9jmp — sanitize-html < 1.4.3
  does not sanitize input recursively; may allow arbitrary JavaScript execution (XSS).
  Fixed in 1.4.3. Sources: OSV (osv.dev/CVE-2016-1000237), GitHub Advisory Database.
  The advisory's own CVSS v3 score is 6.1 (Medium) — that is the advisory's rating
  of the CVE, not a score assigned by this audit to the lab.
- Also bundled: express-jwt 0.1.3 (node_modules read) — see V-4.
