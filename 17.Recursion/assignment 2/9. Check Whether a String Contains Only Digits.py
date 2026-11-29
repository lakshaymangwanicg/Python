def remove(word):
    if word == "":
        return True
    if word[0] < "0" or word[0] > "9":
        return False
    return remove(word[1:])
print(remove(input("Enter a String: ")))