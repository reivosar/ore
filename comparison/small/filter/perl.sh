perl -lane 'print $F[0] if $. > 1 && $F[1] > 150' sales.txt
