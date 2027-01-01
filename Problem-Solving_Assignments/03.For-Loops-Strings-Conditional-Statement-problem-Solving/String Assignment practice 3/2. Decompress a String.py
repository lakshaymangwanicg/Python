sen = input("Enter a string: ")
ch=""
count=0
for i in range(0,len(sen)):
    if i%2 == 0:
        ch=sen[i]
    elif i%2 != 0:
        count=sen[i]
    if ch and count:
        print(ch * int(count),end="")
        ch=""
        count=0
