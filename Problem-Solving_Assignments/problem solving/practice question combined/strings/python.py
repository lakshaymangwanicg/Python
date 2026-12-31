# 1. Count letters

inp = input("Enter string: ").lower().split()
word = "abcdefghijklmnopqrstuvwxyz"
count = 0
if word in inp:
    count+=1
print(count)