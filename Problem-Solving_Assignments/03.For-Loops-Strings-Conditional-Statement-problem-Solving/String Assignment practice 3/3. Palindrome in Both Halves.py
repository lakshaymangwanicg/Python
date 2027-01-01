# word = input("Enter a String: ")
# if len(word)%2==1:
#     print("Not Palindrome")
# if word[0:((len(word)-1)//2)] == word[((len(word)-1)//2):0:-1] and word[len(word)//2:len(word)-1] == word[len(word)-1:(len(word))//2:-1]:
#     print("correct")
# else:
#     print("There is not palindrome")
# word[0:2] == word[2:0:-1] and word[3:5] == word[5:3:-1]




# s = input("Enter a string: ")
# n= len(s)
# mid=n//2
# str1 = ""
# str2 = ""
# for i in range(mid):
#     str1 += s[i]
# for j in range(mid,n):
#     str2 += s[j]
# # print(str1,str2)

# def palin(p):
#     for i in range(len(p)):
#         for j in range(len(p)-1,-1,-1):
#             if j>i and p[i] == p[j]:
#                 return True
#             else:
#                 return
# if palin(str1) and palin(str2):
#     print("yes")
# else:
#     print("No")




















n = int(input())
s = input().strip()

mid = n // 2
str1 = ""
str2 = ""

for i in range(mid):
    str1 += s[i]
for j in range(mid, n):
    str2 += s[j]

def palin(p):
    left = 0
    right = len(p) - 1
    while left < right:
        if p[left] != p[right]:
            return False
        left += 1
        right -= 1
    return True

if palin("abc") and palin("bcb"):
    print("yes")
else:
    print("no")