import csv
new_record = [103, "Amit"]
with open("products.csv", mode="a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(new_record)