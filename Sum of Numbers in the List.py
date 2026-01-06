nums_list = input().split()
new_list = []

for each_number in nums_list:
    number = int(each_number)
    new_list += [number]
    
sum_of_numbers = sum(new_list)

print(sum_of_numbers)