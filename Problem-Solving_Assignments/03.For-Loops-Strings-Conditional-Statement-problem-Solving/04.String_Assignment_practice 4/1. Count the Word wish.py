def count_wish(word):
    freq = {'w': 0, 'i': 0, 's': 0, 'h': 0}
    for char in word:
        if char in freq:
            freq[char] += 1
    return min(freq.values())
word = input("Enter a string: ").strip()
print(count_wish(word))