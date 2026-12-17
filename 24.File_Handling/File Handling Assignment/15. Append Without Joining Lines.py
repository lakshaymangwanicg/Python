new_message = ""
with open("colors.txt", "a", encoding="utf-8"):
    pass

with open("colors.txt", "r", encoding="utf-8") as file:
    old_contents = file.read()
with open("colors.txt", "a", encoding="utf-8") as file:
    if old_contents != "" and not old_contents.endswith("\n"):
        file.write("\n")
    file.write(new_message + "\n")