import csv
with open('products.csv', 'r', encoding='utf-8', newline='') as file:
    reader = csv.DictReader(file)
    for row in reader:
        if (row['name']) == input("Enter Product Name: "):
            print(row['price'])
