while True:
    try:
        number = int(input())
    except ValueError:
        print("Try again")
        continue

    if number <= 0:
        print("The number must be positive")
        continue

    break

print(number)