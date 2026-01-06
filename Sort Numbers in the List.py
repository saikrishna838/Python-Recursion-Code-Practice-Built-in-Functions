nums_list = input().split(",")
new_list = []

for num in nums_list:
    new_list += [int(num)]

ascending_order = sorted(new_list, reverse = False)
print(ascending_order)
    
