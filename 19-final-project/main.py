def total(expenses):
    return sum(expenses)


def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            return [int(line.strip()) for line in file]
    except FileNotFoundError:
        return []


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for amount in expenses:
            file.write(f"{amount}\n")


expenses = [100, 250, 50]
save("expenses.txt", expenses)

loaded = load("expenses.txt")
print(total(loaded))