nums_list = input().split(",")
new_list = []

for num in nums_list:
    new_list += [int(num)]
    
descending_order = sorted(new_list, reverse = True)
largest_num = descending_order[0]
print(largest_num)