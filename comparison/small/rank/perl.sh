perl -lane 'next if $. == 1; $a = $F[1] * $F[2]; print "$F[0] ", $a >= 1000 ? "gold" : $a >= 300 ? "silver" : "bronze"' sales.txt
