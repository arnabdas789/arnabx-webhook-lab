import json
from http.server import HTTPServer, BaseHTTPRequestHandler

class MockHandler(BaseHTTPRequestHandler):
    def _reply(self, payload, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps(payload, indent=2).encode())

    def do_GET(self):
        self._reply({"service": "ArnabX Mock API", "path": self.path, "status": "healthy"})

    def do_POST(self):
        size = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(size).decode() if size else "{}"
        self._reply({"received": json.loads(body), "path": self.path, "method": "POST"}, 201)

print("📡 ArnabX Mock Webhook Server listening on http://0.0.0")
HTTPServer(("0.0.0.0", 8090), MockHandler).serve_forever()
