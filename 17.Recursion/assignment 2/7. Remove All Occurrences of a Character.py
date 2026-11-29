def remove(word,letter,n=0):
    if n == len(word):
        return ""
    if word[n] == letter:
        return remove(word,letter,n+1)
    return word[n] + remove(word,letter,n+1)
print(remove(input("Enter a String: "),input("Enter a Letter: ")))