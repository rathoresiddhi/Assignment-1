# While Loop Problems
# 1 Write a program using a while loop to find the reverse of a number and check if the reversed number is prime. Example: Input = 73 → Reverse = 37 → Prime.

num = int(input("Enter a number: "))
rev = 0
temp = num

 
while temp > 0:
    rev = rev * 10 + temp % 10
    temp = temp // 10

print(f"Reversed number: {rev}")

if rev < 2:
    print(f"{rev} is NOT a prime number.")
else:
    for i in range(2, rev):
        if rev % i == 0:
            print(f"{rev} is NOT a prime number.")
            break
    else:
        print(f"{rev} is a prime number.")

# 2 Write a program that continues to accept numbers from the user until the sum of digits of all numbers entered becomes greater than 100
 

total_sum = 0

while total_sum <= 100:
    num = int(input("Enter a number: "))
    
     
    digit_sum = 0
    temp = num
    while temp > 0:
        digit_sum += temp % 10
        temp //= 10
    
    total_sum += digit_sum
    print(f"Current sum of digits: {total_sum}")

print("Sum of digits exceeded 100. Program ends.")

# 13 Write a program using a while loop to check whether a number is a Duck number (a number containing zero but not starting with zero, e.g., 202, 1203).
 
total_sum = 0

while total_sum <= 100:
    num = int(input("Enter a number: "))
    
     
    digit_sum = 0
    temp = num
    while temp > 0:
        digit_sum += temp % 10
        temp //= 10
    
    total_sum += digit_sum
    print(f"Current sum of digits: {total_sum}")

print("Sum of digits exceeded 100 Program ends")

# 14 Write a program using a while loop to accept a number and check if it is a Happy number. (A number is happy if repeatedly replacing it with the sum of squares of its digits eventually reaches 1). Example: 19 is a happy number
 
num = int(input("Enter a number: "))
temp = num

while temp != 1 and temp != 4:   
    sum_squares = 0
    while temp > 0:
        digit = temp % 10
        sum_squares += digit ** 2
        temp //= 10
    temp = sum_squares

if temp == 1:
    print(f"{num} is a Happy number")
else:
    print(f"{num} is NOT a Happy number")

# 15 Write a program using a while loop to find the largest prime factor of a given number
 

num = int(input("Enter a number: "))
n = num
largest_factor = 1
factor = 2

while factor <= n:
    if n % factor == 0:
        largest_factor = factor
        n //= factor
    else:
        factor += 1

print(f"The largest prime factor of {num} is {largest_factor}")

# 16 Write a program to repeatedly accept a string from the user until the string entered is a palindrome
 
while True:
    s = input("Enter a string: ")
    
     
    if s == s[::-1]:
        print(f"'{s}' is a palindrome. Program ends")
        break
    else:
        print(f"'{s}' is NOT a palindrome. Try again")

# 17 Write a program using a while loop to compute the sum of digits of a number until the result becomes a single-digit number (Digital root). Example: 9875 => 9+8+7+5=29 => 2+9=11 => 1+1=2.
 

num = int(input("Enter a number: "))

while num > 9:   
    sum_digits = 0
    temp = num
    while temp > 0:
        sum_digits += temp % 10
        temp //= 10
    num = sum_digits

print(f"The digital root is {num}")

# 18 Write a program using a while loop to generate the Collatz sequence for a given number. (Rule: If n is even => n/2, if odd => 3n+1. Continue until n=1).

n = int(input("Enter a number: "))
print("Collatz sequence:")

while n != 1:
    print(n, end=" -> ")
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1

print(1)  

# 19 Write a program using a while loop to accept a number and check whether it is a Kaprekar number.
 
num = int(input("Enter a number: "))
square = num * num
temp = square
divisor = 1
is_kaprekar = False

while divisor <= square:
    left = temp // divisor
    right = temp % divisor
    if right != 0 and left + right == num:
        is_kaprekar = True
        break
    divisor *= 10

if is_kaprekar or num == 1:   
    print(f"{num} is a Kaprekar number.")
else:
    print(f"{num} is NOT a Kaprekar number.")
     
# 20 Write a program to simulate an ATM machine using a while loop where a user can:

balance = 0   

while True:
    print("\nATM Menu:")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        print(f"Balance: ${balance}")
    elif choice == '2':
        amount = float(input("Enter deposit amount: "))
        balance += amount
        print(f"${amount} deposited")
    elif choice == '3':
        amount = float(input("Enter withdrawal amount: "))
        if amount > balance:
            print("Insufficient balance!")
        else:
            balance -= amount
            print(f"${amount} withdrawn")
    elif choice == '4':
        print("Exiting... Thank you!")
        break
    else:
        print("Invalid choice. Try again")