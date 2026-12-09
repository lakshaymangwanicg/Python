marks = (input("Enter Marks: ")).split("/")
for i in marks:
        total = 0
        student = i.split()
        for j in student:
                total += int(j)
        avg = total / len(student)
        print("Marks:", student)
        print("Total:", total)
        print("Average:", avg)
        print()
