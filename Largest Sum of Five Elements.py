numbers_list = input().split(",")
new_list = []

for each_number in numbers_list:
    new_list += [int(each_number)] 
    
descending_order = sorted(new_list, reverse= True)
first_five_numbers = descending_order[:5]

addition_of_nums = sum(first_five_numbers)
print(addition_of_nums)