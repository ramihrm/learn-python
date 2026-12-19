# Outer loop: rows 1-10
for r in range(1, 11):
    # Inner loop: columns 1-10
    for c in range(1, 11):
        print(r * c, end=" ")
    print()