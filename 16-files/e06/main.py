import csv

with open("data.csv", encoding="utf-8", newline="") as file:
    rows = csv.DictReader(file)
    total = sum(int(row["points"]) for row in rows)

print(total)