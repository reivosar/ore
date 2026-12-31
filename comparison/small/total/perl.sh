perl -lane '$total += $F[1] * $F[2] if $. > 1; END { print $total }' sales.txt
