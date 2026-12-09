# Tool Gap & Remediation Plan — General Bug Bounty
Date: 2026-12-10 · No tool was installed, repaired, or configured in this audit.

## 1. Reconciliation: "16 claimed" vs "15 listed"
Root cause found, two separate slips in my own earlier reporting:
- The TOOL_AUDIT.md table contained **16 rows** (the claimed 16).
- My chat summary and the public GitHub report listed only **15 names** — `nslookup`
  was dropped from the name list while the count "16" was kept.
- A third inconsistency: `grep`, `awk`, and `sed` were also verified present in the
  first PATH sweep but were silently excluded from the 16 (treated as generic text
  utilities) without stating that counting rule.

Corrected, fully re-verified count (2026-12-10, every tool re-run):
**19 tools VERIFIED** under the inclusive rule (everything whose version was actually
printed), or **16** under the named-security-tool rule (excluding grep/awk/sed).
The table below is the single source of truth; both counts derive from it.

| # | Tool | Version (actual output) | Verification command | Result |
|---|---|---|---|---|
| 1 | curl | 8.5.0 | `curl --version` | VERIFIED |
| 2 | jq | 1.7 | `jq --version` | VERIFIED |
| 3 | ripgrep | 14.1.0 | `rg --version` | VERIFIED |
| 4 | grep (GNU) | 3.11 | `grep --version` | VERIFIED |
| 5 | awk (GNU) | 5.2.1 | `awk --version` | VERIFIED |
| 6 | sed (GNU) | 4.9 | `sed --version` | VERIFIED |
| 7 | Python | 3.12.3 | `python3 --version` | VERIFIED |
| 8 | Node.js | v24.22.1 | `node --version` | VERIFIED |
| 9 | git | 2.43.0 | `git --version` | VERIFIED |
| 10 | OpenSSL | 3.0.13 | `openssl version` | VERIFIED |
| 11 | dig | 9.18.39 | `dig -v` | VERIFIED |
| 12 | nslookup | 9.18.39 | `nslookup -version` | VERIFIED (the name dropped in the "15" list) |
| 13 | sqlite3 | 3.45.1 | `sqlite3 --version` | VERIFIED |
| 14 | ffuf | 2.3.0 | `~/workspace/tools/ffuf/ffuf -V` | VERIFIED (not on PATH) |
| 15 | httpx (ProjectDiscovery) | v1.12.0 | `~/workspace/tools/pd/httpx -version` (grep version line; banner fills line 1) | VERIFIED (not on PATH) |
| 16 | katana | v1.8.0 | `~/workspace/tools/pd/katana -version` (grep version line) | VERIFIED (not on PATH) |
| 17 | nuclei | v3.11.1 | `~/workspace/tools/pd/nuclei -version` | VERIFIED (not on PATH) |
| 18 | semgrep | 1.186.0 | `~/workspace/tools/venvs/semgrep/bin/semgrep --version` | VERIFIED (venv only) |
| 19 | slither | 0.11.6 | `~/workspace/tools/venvs/slither/bin/slither --version` | VERIFIED (venv only) |

## 2. uro audit — earlier "broken" verdict CORRECTED
- Symptom: `~/.local/bin/uro --help` → `ModuleNotFoundError: No module named 'uro'`.
- Actual state: the uro **package IS installed** — version **1.0.2** — at
  `/home/hatch/.local/lib/python3.12/site-packages/` (`uro/` + `uro-1.0.2.dist-info/`,
  seen in the site-packages listing). The console script in `~/.local/bin/` is a
  standard setuptools entry point (`from uro.uro import main`).
- Root cause: this VM's exec runs as **root** with HOME=/home/hatch. Python reports
  `ENABLE_USER_SITE: False` in that context, so the user site-packages directory is
  excluded from `sys.path` and the interpreter cannot see the package. It is an
  environment/identity mismatch, not a broken install and not a Python 3.12
  incompatibility (uro is pure Python).
- Proof: `PYTHONPATH=/home/hatch/.local/lib/python3.12/site-packages ~/.local/bin/uro --help`
  prints the full usage text and exits cleanly.
- Corrected status: **VERIFIED WORKING, with a required invocation prefix** in this
  runtime. My earlier "present but broken" label was wrong; the first audit stopped
  at the traceback and did not check user site-packages.
- Repair options (none applied; all need user approval where they change anything):
  1. **Zero-install (recommended):** always call uro with the PYTHONPATH prefix above,
     or from a shell running as the hatch user, where user site is enabled.
  2. Install uro into the semgrep-style venv pattern already used in ~/workspace/tools/venvs
     (one `pip install uro` inside a dedicated venv) — an install; needs approval.
  3. Remove the orphan-looking entry point — NOT recommended; the install is healthy.

## 3. Missing tools (unchanged from first audit; re-stated as gaps, not defects)
Proxy/traffic (Burp/ZAP/mitmproxy/Wireshark/tcpdump), recon (subfinder/amass/naabu/nmap/
whois), vuln-specific (sqlmap/dalfox/jwt_tool/graphql tools), secrets (gitleaks/trufflehog),
mobile (jadx/apktool/frida/objection/MobSF), cloud (prowler/scoutsuite/pacu), container/IaC
(trivy/grype/checkov/tfsec), AI eval (garak/promptfoo/pyrit), DB clients beyond sqlite3,
docker, go, java. Full list in TOOL_AUDIT.md.

## 4. Remediation priorities (impact-first; every item needs separate approval)
- P1 — uro invocation note: zero cost, zero install; just record the PYTHONPATH prefix
  wherever uro is referenced. Restores the URL-filtering step of web_vuln_scanner flows.
- P2 — PATH registration for the five workspace tools (ffuf, pd-httpx, katana, nuclei):
  they work today only by absolute path; a documented path note (not a system change)
  removes the most common execution friction.
- P3 — One intercepting proxy (mitmproxy is the lightest fit for this VM): unlocks the
  manual traffic-inspection method that SKILL.md Phase 4 names first. Install = approval.
- P4 — gitleaks or trufflehog (single static binary): unlocks the JS/secrets layer.
  Install = approval.
- P5 — subfinder + naabu (ProjectDiscovery, same family as the tools already present):
  closes the recon gap next to the existing httpx/katana/nuclei set. Install = approval.
- P6 — Mobile toolchain (jadx first): largest install, lowest current demand; defer
  until a mobile program is actually chosen.
- Not recommended now: full cloud-scanner and container suites — no active program
  needs them; config-review methodology already covers the current workload.
