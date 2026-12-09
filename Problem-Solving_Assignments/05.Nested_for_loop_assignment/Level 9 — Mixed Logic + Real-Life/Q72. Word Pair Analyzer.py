word = input("Enter a Sentence: ").split()

for i in range(len(word)):
    for j in range(i + 1, len(word)):
        print("Pair:", word[i], word[j])
        print("Length:", len(word[i]), len(word[j]))

        if word[i][0] == word[j][0]:
            print("Same")
        else:
            print("Different")

        print()