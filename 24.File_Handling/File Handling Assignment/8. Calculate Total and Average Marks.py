total = 0
count = 0
with open("01.students.txt", "r", encoding="utf-8") as file:
    for line in file:
        text = line.strip()
        if text != "":
            total += int(text)
            count += 1
if count == 0:
    print("No marks available")
else:
    print("Total:", total)
    print("Average:", total / count)