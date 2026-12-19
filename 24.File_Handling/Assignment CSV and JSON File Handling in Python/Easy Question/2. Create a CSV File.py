import csv

with open('products.csv', 'w', encoding='utf-8', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['name', 'price'])
    writer.writerows([['Pen', 10], ['Notebook', 50],['Pencil', 5]])