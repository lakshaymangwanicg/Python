# 1. Create a tuple containing five numbers and print it.

numbers = (10, 20, 30, 40, 50)

print(numbers)


# 2. Create a tuple containing your name, age, and city.
# Print each value using indexing.

details = ("Lakshay", 19, "Ahmedabad")

print(details[0])
print(details[1])
print(details[2])


# 3. Create a tuple of six fruits.
# Print the first, third, and last elements.

fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes", "Pineapple")

print(fruits[0])
print(fruits[2])
print(fruits[-1])


# 4. Create a tuple of numbers from 1 to 10.
# Print the elements from index 2 to index 6 using slicing.

numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

print(numbers[2:7])


# 5. Reverse a tuple using slicing.

numbers = (10, 20, 30, 40, 50)

print(numbers[::-1])


# 6. Join two tuples using the + operator.

tuple1 = (10, 20, 30)
tuple2 = (40, 50, 60)

result = tuple1 + tuple2

print(result)


# 7. Repeat a tuple three times using the * operator.

numbers = (1, 2, 3)

result = numbers * 3

print(result)


# 8. Check whether the number 50 exists in a given tuple.

numbers = (10, 20, 30, 40, 50, 60)

print(50 in numbers)


# 9. Count how many times the number 10 appears in a tuple.

numbers = (10, 20, 10, 30, 10, 40, 10)

print(numbers.count(10))


# 10. Find the smallest, largest, and total of all numbers in a tuple.

numbers = (25, 10, 45, 5, 30, 50)

print("Smallest:", min(numbers))
print("Largest:", max(numbers))
print("Total:", sum(numbers))


# 11. Use a for loop to print every element of a tuple.

fruits = ("Apple", "Banana", "Mango", "Orange", "Grapes")

for fruit in fruits:
    print(fruit)


# 12. Create a tuple with one element and check its data type.

numbers = (10,)

print(type(numbers))


# 13. Try to change an element in a tuple.
# Observe the error and explain why it occurs.

# numbers = (10, 20, 30)

# numbers[1] = 100

# print(numbers)

# Error: TypeError
# Tuples are immutable, which means we cannot change their elements
# after creating them.


# 14. Unpack a tuple containing a person's name, age, and marks
# into three variables.

student = ("Lakshay", 19, 85)

name, age, marks = student

print("Name:", name)
print("Age:", age)
print("Marks:", marks)


# 15. Swap two variables using tuple unpacking.

a = 10
b = 20

a, b = b, a

print("a =", a)
print("b =", b)