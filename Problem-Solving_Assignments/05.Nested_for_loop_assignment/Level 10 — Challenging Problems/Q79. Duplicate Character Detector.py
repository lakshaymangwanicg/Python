word = input("Enter a Word: ")
for i in range(len(word)):
    for j in range(0,i):
        if word[i] == word[j]:
            if word[i] not in word[:i]:
                print(word[i],end=" ")

word = input("Enter a Word: ")

for i in range(len(word)):
    for j in range(0, i):
        if word[i] == word[j]:
            break
    else:
        for j in range(i + 1, len(word)):
            if word[i] == word[j]:
                print(word[i], end=" ")
                break


word = input("Enter a Word: ")
print("Repeated characters:", end=" ")

for i in range(len(word)):
    for j in range(i):
        if word[i] == word[j]:
            if word[i] not in word[:i]:
                print(word[i], end=" ")
            break