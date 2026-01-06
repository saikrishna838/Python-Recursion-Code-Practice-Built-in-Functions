list_a = input().split(",")
list_x = []

for num in list_a:
    list_x += [int(num)**2]


ascending_order = sorted((list_x), reverse = False)
print(ascending_order)
