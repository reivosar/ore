import json
import re
import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer

db = sqlite3.connect("todo.db", autocommit=True)
db.row_factory = sqlite3.Row
db.execute("CREATE TABLE IF NOT EXISTS todo (id INTEGER PRIMARY KEY, text TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)")

TYPES = {"text": str, "done": bool}


def show(row):
    return {"id": row["id"], "text": row["text"], "done": bool(row["done"])}


def find(id):
    return db.execute("SELECT * FROM todo WHERE id = ?", (id,)).fetchone()


def valid(body):
    return isinstance(body, dict) and all(k in TYPES and type(v) is TYPES[k] for k, v in body.items())


class Handler(BaseHTTPRequestHandler):
    def send(self, status, value):
        self.send_response(status)
        self.send_header("content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(value, separators=(",", ":")).encode())

    def body(self):
        try:
            return json.loads(self.rfile.read(int(self.headers.get("content-length", 0))))
        except ValueError:
            return None

    def handle_todo(self):
        match = re.fullmatch(r"/todo(?:/(\d+))?", self.path)
        if not match:
            return self.send(404, {"error": "not found"})
        id = match[1]
        if not id and self.command == "GET":
            return self.send(200, [show(row) for row in db.execute("SELECT * FROM todo")])
        if not id and self.command == "POST":
            body = self.body()
            if not valid(body) or "text" not in body:
                return self.send(400, {"error": "invalid"})
            cursor = db.execute("INSERT INTO todo (text, done) VALUES (?, ?)", (body["text"], body.get("done", False)))
            return self.send(201, show(find(cursor.lastrowid)))
        if not id:
            return self.send(405, {"error": "method not allowed"})

        row = find(id)
        if not row:
            return self.send(404, {"error": "not found"})
        if self.command == "GET":
            return self.send(200, show(row))
        if self.command == "PATCH":
            body = self.body()
            if not valid(body):
                return self.send(400, {"error": "invalid"})
            new = {**show(row), **body}
            db.execute("UPDATE todo SET text = ?, done = ? WHERE id = ?", (new["text"], new["done"], id))
            return self.send(200, show(find(id)))
        if self.command == "DELETE":
            db.execute("DELETE FROM todo WHERE id = ?", (id,))
            return self.send(200, show(row))
        self.send(405, {"error": "method not allowed"})

    do_GET = do_POST = do_PATCH = do_DELETE = handle_todo


HTTPServer(("127.0.0.1", 38472), Handler).serve_forever()
