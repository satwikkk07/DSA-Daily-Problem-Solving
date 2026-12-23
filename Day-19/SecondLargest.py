numbers = [10, 20, 30, 40, 40, 50]

first = second = float('-inf')

for num in numbers:
    if num > first:
        second = first
        first = num
    elif first > num > second:
        second = num

if second == float('-inf'):
    print("No second-largest distinct element")
else:
    print(second)