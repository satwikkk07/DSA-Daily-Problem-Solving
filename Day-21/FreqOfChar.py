text = input("Enter a string: ")  #SP

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print(frequency)

#{'S': 1, 'P': 1}