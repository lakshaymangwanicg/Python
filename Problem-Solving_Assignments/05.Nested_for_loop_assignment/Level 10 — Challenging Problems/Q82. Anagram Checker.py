word = input("Enter a Word: ")
out = input("Enter a Word: ")
if len(word) == len(out):
    for i in word:
        if i in out:
            continue
        else:
            print("not anagram")
            break
    else:
        print("anagram")
else:
    print("not anagram")