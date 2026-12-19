import json
with open("student.json", "r") as file:
    student = json.load(file)
print(f"Name: {student['name']}")
print(f"Age: {student['marks']}")
print(f"Course: {student['passed']}") 