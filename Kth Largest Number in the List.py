numbers_list = input().split(",")
k = int(input())
new_list = []

for each_num in numbers_list:
    new_list += [int(each_num)]
    
descending_order = sorted(new_list, reverse = True)
kth_largest_number = descending_order[k - 1]
print(kth_largest_number)