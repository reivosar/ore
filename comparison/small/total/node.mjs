import { readFileSync } from "node:fs"

const rows = readFileSync("sales.txt", "utf8").trim().split("\n").slice(1).map(line => line.split(" "))
console.log(rows.reduce((total, [, price, count]) => total + price * count, 0))
