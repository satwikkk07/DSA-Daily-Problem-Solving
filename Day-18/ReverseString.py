text = input("Enter a string: ")

reverse = text[::-1]

print(reverse)


#2nd Approach
text = input("Enter a string: ")        
reverse = ""
for i in text:
    reverse = i + reverse    #abc = cba = c + ba 
print(reverse)