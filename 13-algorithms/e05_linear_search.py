def find(values, target):
    for i in range(len(values)):
        if values[i] == target:
            return i
    return -1

target = int(input())
print(find([4, 8, 2], target))