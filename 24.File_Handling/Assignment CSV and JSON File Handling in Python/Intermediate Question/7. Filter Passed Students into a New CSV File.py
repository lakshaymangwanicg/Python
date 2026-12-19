import csv
with open('student.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        if int(row['marks']) >= 40:
            print(row['name'],row['marks'])
