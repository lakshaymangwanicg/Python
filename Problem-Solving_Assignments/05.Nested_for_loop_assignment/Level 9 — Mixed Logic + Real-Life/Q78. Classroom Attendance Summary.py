att = input("Enter Attendance: ").split("/")
max_present = 0
max_student = 0
count = 0
for i in att:
    total = 0
    t = 0
    count += 1

    student = i.split()

    for j in student:
        if j == "P":
            total += 1
        elif j == "A":
            t += 1

    print(f"Student {count}")
    print("Present:", total)
    print("Absent:", t)
    print()

    if total > max_present:
        max_present = total
        max_student = count

print("Highest Attendance:")
print("Student:", max_student)
print("Present:", max_present)