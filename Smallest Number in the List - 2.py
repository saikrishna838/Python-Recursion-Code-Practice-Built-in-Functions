num_list = input().split(",")
new_list = []

for num in num_list:
    new_list += [int(num)]
    
ascending_order = sorted(new_list)
smallest_num = ascending_order[0]
print(smallest_num)