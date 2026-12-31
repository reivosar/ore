import { readFileSync } from "node:fs"

const rows = readFileSync("sales.txt", "utf8").trim().split("\n").slice(1).map(line => line.split(" "))
for (const [name, price] of rows) if (Number(price) > 150) console.log(name)
