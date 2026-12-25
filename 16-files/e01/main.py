with open("notes.txt", encoding="utf-8") as file:
    text = file.read()

lines = text.splitlines()
print(len(lines))