from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


def big():
    return [
        file.name
        for file in sorted(Path(".").iterdir())
        if file.is_file() and file.stat().st_size > 1_000_000
    ]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/big":
            self.send_error(404)
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write("\n".join(big()).encode())


ThreadingHTTPServer(("127.0.0.1", 8101), Handler).serve_forever()
