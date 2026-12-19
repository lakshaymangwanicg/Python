import csv

with open('student.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    count = 0
    for row in reader:
        count+=int(row['marks'])
    print(count)
    print(count/(len(row)+1))

