def total(expenses):
    return sum(expenses)


def add_expense(expenses):
    cents = int(input("Cents: "))
    expenses.append(cents)


def main():
    expenses = []

    while True:
        choice = input("1 add, 2 total, 0 exit: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            print(total(expenses))
        elif choice == "0":
            break


main()