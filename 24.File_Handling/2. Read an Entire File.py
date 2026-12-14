file = open("message.txt", "r", encoding="utf-8")
content = file.read()
print(content, end="")
file.close()