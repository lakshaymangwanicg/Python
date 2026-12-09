word = input("Enter Alphabets: ")
num = int(input("Enter a Number: "))
for i in range(num):
    for j in range(1,num+1):
        print(word[i]+str(j),end=" ")
    print()

