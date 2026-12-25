def total(prices):
    return sum(prices)

amount = total([2, 3])

if amount > 10:
    print("Over the limit")
else:
    print("Within the limit")