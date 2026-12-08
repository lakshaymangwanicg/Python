# Problem Statement: Create a dictionary from the given name and age, then print the dictionary. Input:

name = input("Enter name: ")
age = int(input("Enter age: "))
student = {"name": name,"age": age}
print(student)




# Problem Statement: Given a dictionary and a key, print the value for that key. Input:


student = {"name": "Ravi","city": "Pune"}
key = input("Enter key: ")
print(student[key])


# Q3. Problem Statement: Given a dictionary of a product and its price, update the price and print the dictionary. Input:



product = {"item": "pen","price": 10}
product["price"] = 15
print(product)


# Q4.Problem Statement: Given a dictionary and a new key-value pair, add the pair and print the dictionary. Input:



student = {"name": "Mina"}
student["course"] = "Python"
print(student)


# Q5. Problem Statement: Given a dictionary and a new key-value pair, add the pair and print the dictionary. Input:



colors = {"red": "#f00","green": "#0f0","blue": "#00f"}
colors.pop("green")
print(colors)


# Q6.Problem Statement: Given a dictionary of subject marks, print each subject and mark on a separate line in the input order. Input:


marks = {"Math": 90,"Science": 85,"English": 88}
for key, value in marks.items():
    print(key, value)


# Q7.Problem Statement: Given a dictionary and a key that may be missing, print its value. If the key is missing, print Unknown. Input:



student = {"name": "Arun","age": 20}
key = input("Enter key: ")
print(student.get(key, "Unknown"))


# Q8.Problem Statement: Given a dictionary of item names and prices, print the total price of all items. Input:



products = {
    "book": 120,
    "pen": 15,
    "bag": 500
}

total = 0

for price in products.values():
    total = total + price

print(total)


# Q9. Problem Statement: Given two dictionaries, combine them and print the result. If a key appears in both, use the value from the second dictionary. Input:



a = {"a": 1,"b": 2}
b = {"b": 5,"c": 3}
a.update(b)
print(a)


# Q10. Problem Statement: Given a list of words, count how many times each word appears. Print the word-count dictionary. Input:



words = input("Enter words: ").split()
count = {}
for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1
print(count)


# Q11. Problem Statement: Given a dictionary of students and their marks, print the name and marks of the student with the highest marks. The highest score is unique. Input:



marks = {"Asha": 82,"Ravi": 95,"Mina": 88}
highest = 0
name = ""
for key, value in marks.items():
    if value > highest:
        highest = value
        name = key
print(name, highest)


# Q12. Nested Dictionary

students = {"Asha": {"Math": 90,"Science": 85},"Ravi": {"Math": 78,"Science": 92}}
name = input("Enter student name: ")
subject = input("Enter subject: ")
print(students[name][subject])


# Q13. Problem Statement: Given a dictionary mapping names to unique ID numbers, create and print a new dictionary mapping each ID number to its name. Input:


students = {"Asha": 101,"Ravi": 102,"Mina": 103}
new = {}
for key, value in students.items():
    new[value] = key
print(new)
