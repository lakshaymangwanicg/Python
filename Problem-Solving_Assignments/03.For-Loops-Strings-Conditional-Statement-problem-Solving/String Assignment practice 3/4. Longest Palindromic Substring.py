word = input("Enter a String: ")
max = 0
for i in range(len(word)):
    for j in range(i,len(word)+1):
        sub = word[i:j+1]
        if sub == sub[::-1]:
            length = len(sub)
            if(length>max):
                max=length
print(max)