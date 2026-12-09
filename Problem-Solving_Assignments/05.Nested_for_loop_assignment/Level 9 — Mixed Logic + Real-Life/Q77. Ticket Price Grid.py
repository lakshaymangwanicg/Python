row = int(input("Enter Rows Number: "))
col = int(input("Enter Column Number: "))

for i in range(row):
    for j in range(col):
        if j%2==0:
            print(100,end=" ")
        else:
            print(150,end=" ")
    print()