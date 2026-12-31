import csv

for row in csv.DictReader(open("sales.txt"), delimiter=" "):
    if int(row["price"]) > 150:
        print(row["name"])
