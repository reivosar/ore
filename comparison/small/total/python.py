import csv

rows = csv.DictReader(open("sales.txt"), delimiter=" ")
print(sum(int(row["price"]) * int(row["count"]) for row in rows))
