# # 1. Given a list of numbers, print its first and last items using indexing.

# l = [12, 7, 19, 4, 25]
# print(l[0])
# print(l[-1])


# # 2. Given a list of colors, print the color at the given position.

# l = ["red", "blue", "green", "yellow"]
# print(l[2])


# # 3. Given a list of foods, print the second item from the end using a negative index.

# l = ["bread", "rice", "pasta", "soup", "salad"]
# print(l[-2])


# # 4. Given a list of scores, update the item at the given position.

# l = [60, 75, 80, 90]
# l[1] = 85
# print(l)


# # 5. Given a list of numbers, print its first three items using slicing.

# l = [3, 6, 9, 12, 15, 18]
# print(l[:3])


# # 6. Given a list of letters, print items from index 2 through the end.

# l = ["a", "b", "c", "d", "e"]
# print(l[2:])


# # 7. Given a list of numbers, print every second item starting with the first.

# l = [2, 4, 6, 8, 10, 12, 14]
# print(l[::2])


# # 8. Given a list of letters, reverse the list using slicing.

# l = ["p", "y", "t", "h", "o"]
# print(l[::-1])


# # 9. Given a list of numbers, add a new number at the end using append().

# l = [5, 10, 15]
# l.append(20)
# print(l)


# # 10. Given two lists of numbers, add all items from the second list to the first using extend().

# l1 = [1, 2, 3]
# l2 = [4, 5]
# l1.extend(l2)
# print(l1)


# # 11. Given a list of numbers, count how many times the target number appears.

# l = [4, 2, 4, 7, 4, 9]
# print(l.count(4))


# # 12. Given a list of numbers, arrange them from smallest to largest using sort().

# l = [8, 3, 10, 1, 6]
# l.sort()
# print(l)


# # 13. Given a nested list, print the number in the second row and first column.

# l = [
#     [11, 12, 13],
#     [21, 22, 23]
# ]
# print(l[1][0])


# 14. Given a 2 × 3 matrix, print the sum of each row separately.

l = [
    [1, 2, 3],
    [4, 5, 6]
]

for i in l:
    print(sum(i))


# 15. Given two 2 × 2 matrices, add numbers at matching positions and print the result.

a = [[1, 2],[3, 4]]

b = [[5, 6],[7, 8]]

result = [[0, 0],[0, 0]]

for i in range(2):
    for j in range(2):
        result[i][j] = a[i][j] + b[i][j]

for i in result:
    print(*i)