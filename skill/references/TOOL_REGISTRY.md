# Tool Registry — Categories and Verification

Inventory entries are candidates only. Muse must verify binary path, version, runtime, documentation, and safe use before claiming availability.

## Proxy and traffic — P0
Burp Suite, Caido, OWASP ZAP, mitmproxy, Fiddler, Charles Proxy, Browser DevTools, Wireshark, tcpdump.

## Recon and asset mapping — P1
Subfinder, Amass, Assetfinder, Chaos, Findomain, MassDNS, PureDNS, dnsx, httpx, Naabu, Nmap, Masscan, Shodan, Censys, FOFA, ZoomEye, crt.sh.

## Crawling, content discovery, and fuzzing — P1–P2
Katana, GoSpider, Hakrawler, ParamSpider, Arjun, FFUF, Feroxbuster, Gobuster, Dirsearch, Gau, Waybackurls, Uro, Kiterunner, AFL++, libFuzzer, Schemathesis, RESTler.

## JavaScript and secrets — P1–P2
LinkFinder, SecretFinder, JSFinder, SubJS, GetJS, TruffleHog, Gitleaks, Mantra, Sourcemapper, Retire.js.

## Vulnerability-specific analysis — P1–P3
Nuclei, Dalfox, XSStrike, SQLMap, Ghauri, NoSQLMap, Commix, SSRFmap, Gopherus, JWT_Tool, GraphQLmap, InQL, Clairvoyance, Smuggler, HTTP Request Smuggler, Param Miner, Turbo Intruder, Autorize.

## OAST — P2
Interactsh, Burp Collaborator, Canarytokens, RequestBin, Webhook.site. Use only approved endpoints and avoid sending sensitive data.

## Mobile and cloud — P2–P3
JADX, APKTool, MobSF, Frida, Objection, Drozer, ScoutSuite, Prowler, Pacu, S3Scanner, Cloud_enum.

## AI/LLM evaluation — P2–P3
Garak, Microsoft PyRIT, Promptfoo, Giskard. Evaluate only owned, local, or explicitly authorized models and applications. Avoid submitting sensitive prompts/data to third-party services without approval.

## SAST and code analysis — P1–P2
Semgrep, CodeQL, Bandit, SonarQube.

## Dependency and supply chain — P1–P2
OSV-Scanner, OWASP Dependency-Check, Syft, Grype, Trivy.

## Container and IaC — P2–P3
Trivy, Grype, Dockle, Checkov, tfsec, KICS.

## TLS, DNS, and diagnostics — P0–P2
testssl.sh, SSLyze, OpenSSL, dig, nslookup, whois, traceroute, tcpdump, Wireshark.

## API and browser automation — P1–P2
Postman, Insomnia, Schemathesis, RESTler, OpenAPI validators, GraphQL clients, Playwright, Selenium.

## Database inspection — P1–P2
SQLite clients, PostgreSQL clients, MySQL clients, MongoDB Compass, Redis CLI.

## Utilities and scripting — P0
cURL, HTTPie, jq, grep/rg, awk, sed, anew, qsreplace, unfurl, Python, Go, Bash, Git, Docker.

## Evidence and reporting — P0–P2
Markdown, Git, screenshot annotation, sanitized request/response archives, official FIRST CVSS calculator, CWE/CVE references, report templates, reproduction worksheets.

## Required metadata for every tool
Name; exact version; binary path; installation source; OS/runtime; dependencies; input/output; documentation URL; safe mode; authorization requirements; known limitations; false-positive behavior; verification date; skill modules that consume it.

## Availability labels
- VERIFIED: directly checked in the current runtime.
- DOCUMENTED: stated in a trusted current workspace document but not rechecked.
- UNVERIFIED: old note or unconfirmed claim.
- MISSING: checked and not found.
- NOT APPLICABLE: not needed for the task.

Never infer "installed" from this inventory.
