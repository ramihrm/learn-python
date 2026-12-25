def amount(text):
    try:
        value = int(text)
    except ValueError:
        return None

    return value if value > 0 else None


print(amount("0"), amount("-5"), amount("250"))