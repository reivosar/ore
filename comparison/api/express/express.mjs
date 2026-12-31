import express from "express"
import { DatabaseSync } from "node:sqlite"
import { z } from "zod"

const db = new DatabaseSync("todo.db")
db.exec("CREATE TABLE IF NOT EXISTS todo (id INTEGER PRIMARY KEY, text TEXT NOT NULL, done INTEGER NOT NULL)")

const Todo = z.strictObject({ text: z.string(), done: z.boolean().default(false) })
const Patch = z.strictObject({ text: z.string(), done: z.boolean() }).partial()

const show = row => ({ ...row, done: row.done === 1 })
const find = id => db.prepare("SELECT * FROM todo WHERE id = ?").get(id)
const update = (row, change) => {
  const next = { ...show(row), ...change }
  db.prepare("UPDATE todo SET text = ?, done = ? WHERE id = ?").run(next.text, Number(next.done), row.id)
  return next
}

const app = express()
app.use(express.json())

app.param("id", (req, res, next, id) => {
  req.todo = find(id)
  req.todo ? next() : res.sendStatus(404)
})

app.get("/todo", (req, res) => res.json(db.prepare("SELECT * FROM todo").all().map(show)))
app.get("/todo/:id", (req, res) => res.json(show(req.todo)))
app.post("/todo", (req, res) => {
  const { text, done } = Todo.parse(req.body)
  const { lastInsertRowid } = db.prepare("INSERT INTO todo (text, done) VALUES (?, ?)").run(text, Number(done))
  res.status(201).json(show(find(lastInsertRowid)))
})
app.patch("/todo/:id", (req, res) => res.json(update(req.todo, Patch.parse(req.body))))
app.delete("/todo/:id", (req, res) => {
  db.prepare("DELETE FROM todo WHERE id = ?").run(req.todo.id)
  res.sendStatus(204)
})
// BEGIN finish
app.post("/todo/:id/finish", (req, res) => res.json(update(req.todo, { done: true })))
// END finish

app.use((err, req, res, next) => {
  const invalid = err instanceof z.ZodError || err.status === 400
  res.status(invalid ? 400 : 500).json({ error: invalid ? "invalid" : "server error" })
})

app.listen(38482, "127.0.0.1")
