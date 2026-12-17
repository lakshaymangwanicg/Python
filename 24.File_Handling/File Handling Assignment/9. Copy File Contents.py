with open("01.students.txt", "r", encoding="utf-8") as source:
    contents = source.read()

with open("colors.txt", "w", encoding="utf-8") as destination:
    destination.write(contents)