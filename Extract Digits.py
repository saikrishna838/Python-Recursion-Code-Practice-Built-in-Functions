string = input()
numbers = []
for num in string:
    if num.isdigit():
        numbers += [int(num)]
print(sum(numbers))
print(min(numbers))
print(max(numbers))       