import json
with open("stu.json", "r",encoding='utf-8') as file:
    reader = json.load(file)

id = int(input("Enter I'D: "))
quant = int(input("Enter Quantity: "))
found = False

for i in reader:
    if i["id"] == id:
        i["quantity"] = quant
        found = True
        break
if found:
    with open("stu.json", "w",encoding='utf-8') as file:
        json.dump(reader, file, indent=4)
else:
    print("Product not found")