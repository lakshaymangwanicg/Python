# # 9. Add daily sales

# arr = [120,80,50,100]
# count = 0
# for i in arr:
#     count+=int(i)
# print(count)






# # 10. Count even and odd numbers

# arr = [0,3,8,5,10,12]
# count = 0
# add = 0
# for i in arr :
#     if int(i)%2 == 0:
#         count +=1
#     else:
#         add+=1
# print(f" Even = {count}")
# print(f" Odd = {add}")




# # 11. Count a chosen value

# arr = [4,2,4,7,4,8]
# p = arr.count(4)
# print(p)






# 12. Find the temperature range

# temp = [-3,4,0,9,-1]
# low = 0
# high = max(temp)
# for i in temp:
#     if low < int(i):
#         low = i
#     if high > int(i):
#         high = i 
# print(f" Highest = {low}")
# print(f" Lowest = {high}")
# print(f"difference = {low - high}")





# 13. Busiest day

# visit = [18,24,21,24,19,24]
# count = 0
# for i in visit:
#     p = max(visit)
#     if p == int(i):
#         count+=1
# print(f"Most visitors = {p}")
# print(f"Days = {count}")






# 14. Cheapest ticket

# ticket = [150,120,180,120,160]
# count = 0
# for i in ticket:
#     p = min(ticket)
#     if p == int(i):
#         count+=1
# print(f"Lowest price = {p}")
# print(f"Tickets = {count}")




# 15. Best jump


# ticket = [145,160,155,160,148]
# count = 0
# for i in ticket:
#     p = max(ticket)
#     if p == int(i):
#         count+=1
# print(f"Lowest jump = {p}")
# print(f"Count = {count}")




# 16. Fastest lap

ticket = [58,54,56,54,60,54]
count = 0
for i in ticket:
    p = min(ticket)
    if p == int(i):
        count+=1
print(f"Fastest time = {p}")
print(f"Count = {count}")

