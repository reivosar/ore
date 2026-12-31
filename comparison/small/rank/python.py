import csv

def rank(amount):
    if amount >= 1000: return "gold"
    if amount >= 300: return "silver"
    return "bronze"

for row in csv.DictReader(open("sales.txt"), delimiter=" "):
    print(row["name"], rank(int(row["price"]) * int(row["count"])))
