word = input("Enter a String: ")
total = 0
let = len(word)
for i in range(len(word)):
    for j in range(i,len(word)):
        sub = word[i:j+1]
        if len(sub)<2:
            continue
        for k in range(2, len(sub)):
            if len(sub)%k == 0:
                break
        else:
            total+=1
print(total)
