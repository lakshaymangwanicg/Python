word = input("Enter a String: ")
if len(word)%2==1:
    print("Not Palindrome")
if word[0:((len(word)-1)//2)] == word[((len(word)-1)//2):0:-1] and word[len(word)//2:len(word)-1] == word[len(word)-1:(len(word))//2:-1]:
    print("correct")
else:
    print("There is not palindrome")
# word[0:2] == word[2:0:-1] and word[3:5] == word[5:3:-1]