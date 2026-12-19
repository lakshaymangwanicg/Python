import json,csv
with open("student.json","r",encoding="utf-8") as file:
    data = json.load(file)
    headers = []
    remain = []
    for i in data[0].keys():
        headers.append(i)
    for j in data:
        em = []
        for k in j.values():
            em.append(k)
        remain.append(em)
with open("student.csv","w",encoding="utf-8",newline="") as wfiles:
    write = csv.writer(wfiles)
    write.writerow(headers)
    write.writerows(remain)
