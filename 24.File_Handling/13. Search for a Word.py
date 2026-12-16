word = "python"
occ = 0
with open("01.students.txt", "r", encoding="utf-8") as file:
    for line in file:
        for words in line.split():
            if words.lower() == word.lower():
                occ += 1
print("occurrences:", occ)