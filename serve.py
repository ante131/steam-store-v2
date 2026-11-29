import http.server
import json
import os
import urllib.request

STEAM = "https://store.steampowered.com/"
PORT = 8765


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/steam/"):
            self.proxy(self.path[len("/steam/"):])
        else:
            super().do_GET()

    def proxy(self, target):
        req = urllib.request.Request(
            STEAM + target,
            headers={"User-Agent": "steam-store-v2/1.0 (local)", "Accept": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                body = r.read()
                ctype = r.headers.get("Content-Type", "application/json")
                status = r.status
        except urllib.error.HTTPError as e:
            body = e.read()
            ctype = e.headers.get("Content-Type", "application/json") if e.headers else "application/json"
            status = e.code
        except Exception as e:
            body = json.dumps({"error": str(e)}).encode()
            ctype = "application/json"
            status = 502
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "public, max-age=300")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    print(f"Serving on http://127.0.0.1:{PORT} — open that URL, stop with Ctrl+C")
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
