n = int(input("Enter Number: "))
ra = 0
for rank in range(1, n + 1):
    country = input("Enter Country Name: ").strip()
    if country == "India":
        ra+=rank
print(ra)


