# Problem 1: Create a set from the given numbers and print it. Duplicate values should appear only once.

A = {4, 2, 4, 7}
print(A)


# Problem 2: Given a set and a value, print True if the value is in the set; otherwise print False.

A = {1, 3, 5, 7}
value = 5

print(value in A)


# Problem 3: Given a set and a value, add the value to the set and print the resulting set.

A = {2, 4, 6}
A.add(8)

print(A)


# Problem 4: Given a set and a value, remove the value if it is present and print the resulting set.

A = {10, 20, 30, 40}
A.remove(20)

print(A)


# Problem 5: Given a set, print the number of unique values in it.

A = {"red", "blue", "red", "green", "blue"}

print(len(A))


# Problem 6: Given two sets, print their union: all values that appear in either set.

A = {1, 2, 3}
B = {3, 4, 5}

print(A | B)


# Problem 7: Given two sets, print their intersection: values that appear in both sets.

A = {2, 4, 6, 8}
B = {1, 2, 3, 4}

print(A & B)


# Problem 8: Given two sets, print the difference of the first set minus the second set.

A = {1, 2, 3, 4}
B = {3, 4, 5}

print(A - B)


# Problem 9: Given two sets, print their symmetric difference: values that appear in exactly one of the sets.

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A ^ B)


# Problem 10: Given a set and a list of values to remove, discard each value if present. Print the remaining set.

A = {5, 10, 15, 20}

A.discard(10)
A.discard(25)

print(A)


# Problem 11: Given two sets of student IDs, print the number of IDs that are in both sets.

A = {101, 102, 103, 104, 105}
B = {103, 104, 105, 106}

C = A & B

print(len(C))


# Problem 12: Given two sets, print the values that are in the first set but not the second, followed by the values in the second set but not the first.

A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

print(A - B)
print(B - A)


# Problem 13: Given two groups of participants, print the number of unique participants who appear in either group.

A = {"Asha", "Ben", "Dev"}
B = {"Ben", "Cara", "Dev", "Eli"}

C = A | B

print(len(C))


# Problem 14: Given a set of required skills and a set of a candidate's skills, print the missing required skills.

A = {"Python", "SQL", "Git"}
B = {"Python", "Git", "HTML"}

print(A - B)


# Problem 15: Given three sets, print the values that appear in exactly two of the sets. Each input set contains unique values.

A = {1, 2, 3, 4}
B = {2, 3, 5}
C = {3, 4, 6}

D = (A & B) | (B & C) | (A & C)

D = D - (A & B & C)

print(D)