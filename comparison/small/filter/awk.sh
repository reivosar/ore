awk 'NR > 1 && $2 > 150 { print $1 }' sales.txt
