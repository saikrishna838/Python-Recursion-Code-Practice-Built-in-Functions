numbers = input()
nums_list = numbers.split(",")

length_of_nums_list = len(nums_list)
for i in range(length_of_nums_list):
    nums_list[i] = int(nums_list[i])
    
largest_number = max(nums_list)
smallest_number = min(nums_list)

difference = largest_number - smallest_number
print(difference)
