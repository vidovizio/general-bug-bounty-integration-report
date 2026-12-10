#!/usr/bin/env python3
"""Phase 5 Area-07 / S-2 — CORS three legs on the researcher's own-session
data endpoint; headers only, claim discipline per the sealed case."""
import json, urllib.request, urllib.error, os
BASE = "http://127.0.0.1:3000"
EV = os.path.expanduser("~/workspace/security-lab/phase5/execution-a07")
def call(method, path, token=None, body=None, headers=None, save=None):
    req = urllib.request.Request(BASE + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Content-Type": "application/json"} if body is not None else {})
    if token:
        req.add_header("Authorization", "Bearer " + token)
        req.add_header("Cookie", "token=" + token)
    if headers:
        for k, v in headers.items(): req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            st, hdrs, raw = r.status, dict(r.headers), r.read()
    except urllib.error.HTTPError as e:
        st, hdrs, raw = e.code, dict(e.headers), e.read()
    if save:
        cors = {k: v for k, v in hdrs.items() if k.lower().startswith("access-control") or k.lower() == "vary"}
        json.dump({"path": path, "status": st, "cors_headers": cors}, open(f"{EV}/{save}", "w"), indent=1)
    return st, hdrs, raw
st, _h, _raw = call("POST", "/rest/user/login", body={"email": "phase5a05u@test.local", "password": "Phase5-A05!pass"})
tok = json.loads(_raw)["authentication"]["token"]
st, hdrs, raw = call("GET", "/rest/user/whoami", token=tok)
uid = json.loads(raw)["user"]["id"]
st, hdrs, raw = call("GET", f"/api/Users/{uid}", token=tok)
img = json.loads(raw)["data"]["profileImage"]
json.dump({"user_id": uid, "profileImage_after_s1": img}, open(EV + "/s1_profile_state_after.json", "w"), indent=1)
print("profileImage after S-1:", img)
for tag, hdrs_in in (("legit_origin", {"Origin": "http://127.0.0.1:3000"}),
                     ("evil_origin", {"Origin": "http://evil.example"}),
                     ("no_origin", None)):
    st, h, raw = call("GET", f"/api/Users/{uid}", token=tok, headers=hdrs_in, save=f"s2_{tag}.json")
    cors = {k: v for k, v in h.items() if k.lower().startswith("access-control")}
    print(tag, "->", st, cors)
print("S2 DONE")
