# Q1. Student Details

# student = {
#     "name": "Lakshay",
#     "roll_number": 101,
#     "course": "B.Tech",
#     "city": "Ahmedabad"
# }
# print(student.keys())
# print(student.values())








# Q2. Key-Value Pairs

# countries = {
#     "India": "New Delhi",
#     "Japan": "Tokyo",
#     "France": "Paris",
#     "Germany": "Berlin",
#     "Italy": "Rome"
# }
# for i,j in countries.items():
#     print(f"The Capital of {i} is {j}")







# Q3. Safe Access

# book = {
#     "title": "Python Basics",
#     "author": "R. Sharma",
#     "price": 450
# }
# print(book.get("title"))
# print(book.get("price"))
# print(book.get("author","Not Available"))











# Q4. Clearing a Cart

# cart = {
#     "Apple": 5,
#     "Milk": 2,
#     "Bread": 3,
#     "Rice": 4
# }
# print(cart) 
# cart.clear()
# print(cart) 







# Q5. Total Marks

# marks = {
#     "Maths": 85,
#     "Science": 92,
#     "English": 78,
#     "Python": 95,
#     "Physics": 82
# }

# count = 0
# high = 0
# low = 100
# for i in marks.values():
#     count+=i
#     if high<i:
#         high = i
#     if low>i:
#         low = i
# print(count)
# print(count/len(marks))
# print(high)
# print(low)



# Q6. Search a Product


# products = {
#     "Laptop": 55000,
#     "Phone": 25000,
#     "Keyboard": 1500,
#     "Mouse": 800,
#     "Monitor": 12000
# }

# print(products.get(input("Enter Key Name: "),"Product Not Found"))







# Q7. Check Key and Value

# fruits = {
#     "Apple": 120,
#     "Banana": 50,
#     "Mango": 90
# }

# name = input("Enter fruit name: ")
# price = int(input("Enter price: "))

# if name in fruits.keys():
#     print("Fruit exists")
# else:
#     print("Fruit not found")

# if price in fruits.values():
#     print("Price exists")
# else:
#     print("Price not found")








# Q8. Employee Salaries

# employees = {
#     "Rahul": 35000,
#     "Priya": 55000,
#     "Amit": 28000,
#     "Neha": 48000,
#     "Rohan": 62000
# }

# for i,j in employees.items():
#     if j > 40000:
#         print(i,j)






# Q9. Even and Odd Values

# numbers = {
#     "a": 11,
#     "b": 24,
#     "c": 37,
#     "d": 48,
#     "e": 50
# }
# d1 = {}
# for i,j in numbers.items():
#     if j%2 == 0:
#         d1.update({i:j})
# print(d1)
    



# Q10. Total Revenue Using Two Dictionaries


# price = {
#     "Pen": 10,
#     "Notebook": 50,
#     "Bag": 700,
#     "Bottle": 250
# }

# quantity_sold = {
#     "Pen": 120,
#     "Notebook": 45,
#     "Bag": 8,
#     "Bottle": 20
# }
# add = 0
# for i,j in price.items():
#     print(f"Total Revenue of {i} => {quantity_sold[i]*j}")
#     add+=quantity_sold[i]*j
# print(f"Total Revenue of All Items is {add}")

    


# Q11. Student Report

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }

# high = 0
# word = ""
# for i,j in students.items():
#     count = 0
#     for k,l in j.items():
#         count+=l
#         print(f"Student Name: {i} marks in {k} => {l}")
#     print(f"Total marks of {i} is: {count} and percentage is: {count/len(j)}")
#     if (high<count):
#         high = count
#         name = i
#     print("================================================================")

# print(f"The Student {name} scored highest and highest marks is {high}")
# print("================================================================")






# Q13. Low Stock Alert


# inventory = {
#     "Laptop": 15,
#     "Mouse": 5,
#     "Keyboard": 8,
#     "Monitor": 20,
#     "Headphones": 3
# }
# l = {}
# for i, j in inventory.items():
#     if j<10:
#         l.update({i:j})
# print(l)
# print(f"{len(l)} products with stock below 10")





# Q14. Phone Book


# phone_book = {
#     "Rahul": "9000000001",
#     "Priya": "9000000002",
#     "Amit": "9000000003",
#     "Neha": "9000000004",
#     "Rohan": "9000000005"
# }

# add = input("Enter Your Name: ")
# if add in phone_book.keys():
#     print(phone_book.get(phone_book.values(),"Not Found"))
#     print(phone_book.keys())
#     print(phone_book.items())




# Q15. Restaurant Bill


menu = {
    "Pizza": 250,
    "Burger": 120,
    "Pasta": 180,
    "Sandwich": 100,
    "Coffee": 90
}
print("Coding Gita Dhaba Menu: 🫠")
print("=========================================")
for i,j in menu.items():
    print(f"Dish {i} it's price {j}")
order = {}
print()
print("Enter What You Want?? ")
print()
dish = input("Enter Dish Name: ").title().split(" ")
quant = (input("Enter Quantity of dishes: ")).split(" ")
order = {}
print()
# try:
#     if len(dish) == len(quant):
#         print("Continue")
#     else:
#         raise ValueError("Enter Valid inputs: ")

# except Exception as error:
#     print(error)

    
for i in range(len(dish)):
    if dish[i] in menu:
        order.update({dish[i]:quant[i]})
        total = (menu.get(dish[i]))*int(quant[i])
        print(f" Dish Name : {dish[i]} and total price is {total}")
    else:
        print(f"{dish[i]} is not Available")
print(order)
order.clear()
print(order)