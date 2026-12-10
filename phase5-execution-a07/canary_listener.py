#!/usr/bin/env python3
"""Phase 5 S-1 canary listener: 127.0.0.1:8899 ONLY.
Serves the same 1x1 PNG bytes at any path; logs every request line with
timestamp + source + path to canary.log (the exclusive SSRF evidence)."""
import http.server, base64, datetime, os
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==")
LOG = os.path.expanduser("~/workspace/security-lab/phase5/execution-a07/canary.log")
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        line = f"{datetime.datetime.now(datetime.timezone.utc).isoformat()} src={self.client_address[0]}:{self.client_address[1]} path={self.path}\n"
        with open(LOG, "a") as f: f.write(line)
        self.send_response(200)
        self.send_header("Content-Type", "image/png")
        self.send_header("Content-Length", str(len(PNG)))
        self.end_headers()
        self.wfile.write(PNG)
    def log_message(self, *a): pass
http.server.HTTPServer(("127.0.0.1", 8899), H).serve_forever()
