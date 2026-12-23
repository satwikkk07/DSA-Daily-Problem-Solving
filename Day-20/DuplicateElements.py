numbers = [1, 2, 3, 2, 4, 5, 3]

duplicates = []
seen = set()

for num in numbers:
    if num in seen:
        if num not in duplicates:
            duplicates.append(num)
    else:
        seen.add(num)

print(duplicates)