
# Sum Of Digits

n = int(input("Enter a number: "))
sum = 0

while n > 0:
    digit = n % 10
    sum = sum + digit
    n = n // 10

print("Sum of digits:", sum)   

 # 12 = 1 + 2 = 3 (Sum of all digits in 
 #                 entered number)
