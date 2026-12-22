Text = input("Enter a string to check for palindrome: ")  # Input string to check for palindrome

Text = Text.lower()  # Convert the string to lowercase for case-insensitive comparison

Reverse = Text[::-1]

if Text == Reverse:
    print("The given string is a palindrome")
else:
    print("The given string is not a palindrome")    