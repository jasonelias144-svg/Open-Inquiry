"""Serve only the bundled map and a new temporary, single-user atlas on loopback."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import time
from commons.atlas import Atlas


def run():
    root = Path(__file__).parent
    assets = {"/": ("text/html", root / "index.html"),
              "/style.css": ("text/css", root / "style.css"),
              "/main.js": ("text/javascript", root / "bundle.js")}
    if not assets["/main.js"][1].is_file():
        raise SystemExit("Build bundle.js first. See PUBLIC-GUIDE.md.")

    class Handler(BaseHTTPRequestHandler):
        def respond(self, value, status=200, kind="application/json"):
            data = value if isinstance(value, bytes) else json.dumps(value).encode()
            self.send_response(status)
            self.send_header("Content-Type", kind + "; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Frame-Options", "DENY")
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.headers.get("Host") != address:
                return self.respond({}, 403)
            if self.path == "/map":
                return self.respond({"at": int(time.time()*1000), "view": atlas.view("Visitor")})
            if self.path not in assets:
                return self.respond({}, 404)
            kind, path = assets[self.path]
            self.respond(path.read_bytes(), kind=kind)

        def do_POST(self):
            if (self.path != "/step" or self.headers.get("Host") != address
                    or self.headers.get("Origin") != "http://" + address
                    or self.headers.get_content_type() != "application/json"):
                return self.respond({}, 403)
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 1 <= size <= 16384:
                    raise ValueError("Invalid command size")
                data = json.loads(self.rfile.read(size))
                result = atlas.apply("Visitor", data["id"], data["command"])
            except (ValueError, TypeError, KeyError) as error:
                return self.respond({"error": str(error)}, 400)
            self.respond(result)

    with TemporaryDirectory() as tmp, HTTPServer(("127.0.0.1", 0), Handler) as server:
        atlas = Atlas(Path(tmp) / "demo.sqlite")
        address = f"127.0.0.1:{server.server_port}"
        print("http://" + address, flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("Local replay", atlas.audit())


if __name__ == "__main__":
    run()
