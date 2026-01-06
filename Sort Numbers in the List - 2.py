numbers_list = input().split(",")
new_list = []

for each_number in numbers_list:
    number = int(each_number)
    new_list += [number]
    
descendiong_order = sorted(new_list, reverse = True)
print(descendiong_order)