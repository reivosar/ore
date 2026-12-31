awk 'NR > 1 { total += $2 * $3 } END { print total }' sales.txt
