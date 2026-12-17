with open("colors.txt", "r", encoding="utf-8") as source, \
    open("01.students.txt", "w", encoding="utf-8") as report:
    for line in source:
        parts = line.split()
        if not parts:
            continue

        name = parts[0]
        mark = int(parts[1])
        result = "Pass" if mark >= 40 else "Fail"
        report.write(name + " " + result + "\n")