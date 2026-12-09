# Master Bug Bounty Knowledge Inventory — Muse AI

This is a coverage map, not proof of tool installation or authorization. Priority: P0 fundamentals, P1 core, P2 advanced, P3 specialist.

## Raw materials and knowledge domains

### 1. Web traffic and protocols — P0
HTTP request/response; HTTP/1.1, HTTP/2, HTTP/3; methods; status codes; headers (Host, Origin, Referer, forwarding headers, Authorization, Cookie, Set-Cookie, Cache-Control, ETag, Vary, CSP, CORS); URL paths, parameters, query strings; multipart and form encoding; WebSocket; SSE; caching; compression; redirects; proxies and reverse proxies.

### 2. Data formats and APIs — P0–P2
JSON, XML, DTD/entity processing, REST, GraphQL queries/mutations/subscriptions/schema/introspection, gRPC, Protobuf, SOAP/WSDL, OpenAPI/Swagger, Postman collections, AsyncAPI, webhooks, JWT structure, serialization/deserialization, YAML/TOML/INI, multipart uploads.

### 3. Identity, sessions, and cryptography — P0–P2
Cookies and session lifecycle; JWT/JWK/JWKS; OAuth 2.0; OIDC discovery; SAML; API keys; Bearer and Basic auth; CSRF tokens; HMAC; password reset and magic links; password hashing/salting; MFA/recovery; token expiration/revocation/rotation; key management; certificates; entropy; RBAC/ABAC; privilege boundaries; tenant isolation; secrets management.

### 4. Client-side and browser security — P0–P2
HTML, DOM, JavaScript, TypeScript, CSS, source maps, WASM; LocalStorage, SessionStorage, IndexedDB; service/web workers; postMessage; robots.txt, sitemap.xml, security.txt, crossdomain.xml, clientaccesspolicy.xml, apple-app-site-association, assetlinks.json; browser cache/history; CSP, CORS, SOP, SameSite; iframe/embedding; event handlers; client routing and frontend configuration.

### 5. Infrastructure, network, and cloud — P0–P3
Domains/subdomains; DNS A/AAAA/CNAME/MX/TXT/NS/SRV/PTR; ASN/CIDR; TLS certificates and CT logs; AWS S3, GCS, Azure Blob, DO Spaces; metadata services; Docker and Compose; Kubernetes manifests/RBAC; environment/config files; backups; Git metadata/history; CI/CD; Terraform, CloudFormation, Pulumi, Ansible, Helm; serverless; network topology; firewalls/security groups; container registries; IAM; CDN/edge configuration.

### 6. Mobile — P1–P3
APK/AAB/IPA; AndroidManifest.xml; Info.plist; DEX; Java/Kotlin/Swift; resources; Firebase config; deep links/custom schemes; SQLite; SharedPreferences; exported components; iOS entitlements/Keychain/ATS; mobile API endpoints; certificate pinning; IPC; local storage; mobile authentication.

### 7. Logs, errors, and public archives — P1–P2
Stack traces, debug errors, banners/version headers, application/audit/auth/error logs, crash reports, Wayback/Common Crawl, public code repositories and gists, public documentation/project boards, package registries, vendor advisories. Access only public or authorized materials; do not seek or use exposed credentials.

### 8. Source code and frameworks — P0–P2
PHP, Python, Java, Go, JavaScript, TypeScript, Ruby, C/C++, C#, Kotlin, Swift; Node.js, React, Angular, Vue, Django, Flask, Laravel, Spring, ASP.NET, Express; routing, middleware, ORM, template engines, validation, output encoding, errors, file handling, dependency use.

### 9. Dependencies and SBOM — P1–P2
package.json and lockfiles; requirements/Pipfile/poetry; Gemfile.lock; go.mod/go.sum; Maven/Gradle; Cargo; Composer; NuGet; CycloneDX; SPDX; dependency trees and version constraints; known-vulnerable components; supply-chain metadata.

### 10. Database and cache — P1–P2
SQL schemas/tables/relationships/indexes/stored procedures/permissions/query structures; MongoDB documents; Redis; connection configuration; ORM models; transactions; cache keys/invalidation; tenant data boundaries; backup/restore metadata.

### 11. Business logic and workflows — P1–P2
Registration, login/logout, recovery, email verification, invitations, payments/refunds, coupons, subscriptions, uploads/downloads, ownership transfer, deletion, role changes, approvals, state transitions, inventory/quotas, rate/usage limits, multi-step transactions.

### 12. AI and machine-learning security — P2–P3
Model and agent architecture; system/developer/user prompt boundaries; direct/indirect prompt injection; RAG retrieval and poisoning; tool/function permissions; excessive agency; agent sandbox boundaries; memory/context isolation; data leakage; output validation; training data poisoning; model supply chain; model extraction/inversion; dataset provenance and integrity; multimodal input boundaries; human approval paths. Map threats to MITRE ATLAS and OWASP LLM/GenAI guidance.

### 13. Standards and references — P0–P3
CVE, CWE, CVSS 4.0, CAPEC, OWASP Top 10, OWASP API Security Top 10, WSTG, ASVS, MASVS, MASTG, MITRE ATT&CK, MITRE ATLAS, FIRST CVSS, NIST Cybersecurity Framework, NIST AI RMF, vendor advisories, disclosure policies, research papers.

## Priority meaning
- P0: foundational understanding required for almost all work.
- P1: common bug bounty workflow and vulnerability classes.
- P2: advanced analysis and specialist domains.
- P3: deep specialist work requiring explicit expertise, tooling, and authorization.
