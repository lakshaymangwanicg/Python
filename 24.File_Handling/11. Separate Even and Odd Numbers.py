with open("01.students.txt", "r", encoding="utf-8") as source, \
    open("colors.txt", "w", encoding="utf-8") as even_file, \
    open("01.students copy.txt", "w", encoding="utf-8") as odd_file:
    for line in source:
        text = line.strip()
        if text == "":
            continue

        number = int(text)
        if number % 2 == 0:
            even_file.write(str(number) + "\n")
        else:
            odd_file.write(str(number) + "\n")