line_count = 0
with open("colors.txt", "r", encoding="utf-8") as file:
    for line in file:
        line_count += 1

print("Total lines:", line_count)