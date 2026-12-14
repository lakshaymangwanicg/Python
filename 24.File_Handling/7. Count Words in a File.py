word_count = 0

with open("colors.txt", "r", encoding="utf-8") as file:
    for line in file:
        word_count += len(line.split())

print("Total words:", word_count)