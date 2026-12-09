att = (input("Enter Attendance: ")).split("/")
for i in att:
        total = 0
        t = 0
        student = i.split()
        for j in student:
            if "P" in j:
                total+=1
            elif "A" in j:
                t+=1
        print(f"Student {len(i)}")
        print("Present: ", total)
        print("Absent: ", t)
        print()
