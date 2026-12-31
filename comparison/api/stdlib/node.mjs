import { createServer } from "node:http"
import { DatabaseSync } from "node:sqlite"

const db = new DatabaseSync("todo.db")
db.exec("CREATE TABLE IF NOT EXISTS todo (id INTEGER PRIMARY KEY, text TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)")

const types = { text: "string", done: "boolean" }
const show = row => ({ id: row.id, text: row.text, done: row.done === 1 })
const find = id => db.prepare("SELECT * FROM todo WHERE id = ?").get(id)
const valid = body => body !== null && typeof body === "object" && !Array.isArray(body)
  && Object.entries(body).every(([key, value]) => Object.hasOwn(types, key) && typeof value === types[key])

async function readJson(req) {
  let raw = ""
  for await (const chunk of req) raw += chunk
  try { return JSON.parse(raw) } catch { return null }
}

createServer(async (req, res) => {
  const send = (status, value) => {
    res.writeHead(status, { "content-type": "application/json" })
    res.end(JSON.stringify(value))
  }
  const match = req.url.match(/^\/todo(?:\/(\d+))?$/)
  if (!match) return send(404, { error: "not found" })
  const id = match[1]

  if (!id && req.method === "GET") return send(200, db.prepare("SELECT * FROM todo").all().map(show))
  if (!id && req.method === "POST") {
    const body = await readJson(req)
    if (!valid(body) || body.text === undefined) return send(400, { error: "invalid" })
    const { lastInsertRowid } = db.prepare("INSERT INTO todo (text, done) VALUES (?, ?)").run(body.text, body.done ? 1 : 0)
    return send(201, show(find(lastInsertRowid)))
  }
  if (!id) return send(405, { error: "method not allowed" })

  const row = find(id)
  if (!row) return send(404, { error: "not found" })
  if (req.method === "GET") return send(200, show(row))
  if (req.method === "PATCH") {
    const body = await readJson(req)
    if (!valid(body)) return send(400, { error: "invalid" })
    const next = { ...show(row), ...body }
    db.prepare("UPDATE todo SET text = ?, done = ? WHERE id = ?").run(next.text, next.done ? 1 : 0, id)
    return send(200, show(find(id)))
  }
  if (req.method === "DELETE") {
    db.prepare("DELETE FROM todo WHERE id = ?").run(id)
    return send(200, show(row))
  }
  send(405, { error: "method not allowed" })
}).listen(38471, "127.0.0.1")
