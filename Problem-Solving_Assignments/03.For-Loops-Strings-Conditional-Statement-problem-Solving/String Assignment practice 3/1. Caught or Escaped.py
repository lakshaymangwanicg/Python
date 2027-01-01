number = "0000000001"
target = 000
for i in range(len(number) - 2):
    if (int(number[i]) == (target // 10) // 10 and int(number[i + 1]) == (target // 10) % 10 and int(number[i + 2]) == target % 10):
        print("found")
        break
else:
    print("Not Found")