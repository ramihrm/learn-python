with open("data/numbers.txt", encoding="utf-8") as file:
    numbers = file.readlines()

total = 0
for line in numbers:
    total += int(line.strip())

print(total)