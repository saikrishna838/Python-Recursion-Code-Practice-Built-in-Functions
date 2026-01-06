numbers_list = input().split(",")
new_list = []

for each_num in numbers_list:
    number = int(each_num)
    new_list += [number]
    
sorted_list = sorted(new_list)
second_largest = sorted_list[-2]

print(second_largest)