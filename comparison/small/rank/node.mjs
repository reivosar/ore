import { readFileSync } from "node:fs"

const rank = amount => amount >= 1000 ? "gold" : amount >= 300 ? "silver" : "bronze"

const rows = readFileSync("sales.txt", "utf8").trim().split("\n").slice(1).map(line => line.split(" "))
for (const [name, price, count] of rows) console.log(name, rank(price * count))
