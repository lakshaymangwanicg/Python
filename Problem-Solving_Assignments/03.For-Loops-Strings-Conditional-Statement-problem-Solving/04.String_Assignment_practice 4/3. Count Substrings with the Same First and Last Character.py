word = input("Enter a String: ")
total = 0
let = len(word)
for i in range(len(word)):
    for j in range(i,len(word)):
        sub = word[i:j+1]
        # print(sub)
        if sub[0] == sub[-1]:
            total+=1
print(total)