C-1 — CSRF control inventory (Phase 4, 2026-12-10), evidence files in this folder.
- REST login (POST /rest/user/login) sets NO Set-Cookie header (recorded: empty list
  in set_cookie_attributes.json). The token is returned in the JSON body.
- The server ACCEPTS cookie authentication: GET /rest/user/whoami with only
  "Cookie: token=<jwt>" returned 200 identifying the researcher account
  (whoami_before.json). Cookie-based auth is therefore live server-side.
- Where the app does set the cookie (login helper + profile update in the build:
  res.cookie('token', token)), it passes NO options — no SameSite, HttpOnly, or
  Secure attributes are set by the application (build/lib/insecurity.js,
  build/routes/updateUserProfile.js, read passively in Phase 4 planning).
- No anti-CSRF token is involved in the profile-update flow (demonstrated by C-2).
- Username before C-2: null (whoami_before.json).
