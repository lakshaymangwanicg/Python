import csv
import json
students = []
with open("student.csv", mode="r", encoding="utf-8", newline="") as file:
  reader = csv.DictReader(file)
  for row in reader:
    students.append({"name": row["name"], "marks": int(row["marks"])})
print(students)
with open("student.json", mode="w", encoding="utf-8") as wfile:
  json.dump(students, wfile, indent=4)