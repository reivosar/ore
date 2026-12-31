awk 'NR > 1 { a = $2 * $3; print $1, (a >= 1000 ? "gold" : a >= 300 ? "silver" : "bronze") }' sales.txt
