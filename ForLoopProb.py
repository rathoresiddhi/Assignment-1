# For Loop Problems
# 1 Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number: sum of cubes of digits equals the number itself. Example: 153 => 1³+5³+3³ = 153).
for num in range(100, 1000):
    d1 = num//100
    d2 = (num//10) % 10
    d3 = num % 10

    cube_sum = d1**3 + d2**3 + d3**3

    if num == cube_sum:
        print(num)

# 2 Write a program to generate and display the first n prime numbers using a for loop.
n = int(input("Enter how many prime numbers you want: "))

count = 0    
num = 2      

while count < n:      
    for i in range(2, num):    
        if num % i == 0:
            break
    else:
        print(num, end=" ")
        count += 1
    num += 1

# 3 Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits should not exceed 10.

for num in range(1, 501):
    if num % 3 == 0:               
         
        digit_sum = 0
        for d in str(num):         
            digit_sum += int(d)
        
        if digit_sum <= 10:
            print(num, end=" ")

# 4 Write a program using a for loop to print a pyramid of stars (*) of height n. Example for n=4: 
n = int(input("Enter height of pyramid: "))

for i in range(1, n + 1):
     
    print(" " * (n - i) + "*" * (2 * i - 1))

# 5 Write a program to accept a string and check whether it is a pangram (contains all 26 alphabets at least once) using a for loop.
 
string = input("Enter a string: ").lower()

alphabet = "abcdefghijklmnopqrstuvwxyz"
is_pangram = True

for ch in alphabet:
    if ch not in string:
        is_pangram = False
        break

if is_pangram:
    print("The string is a pangram.")
else:
    print("The string is NOT a pangram.")

# 6 Write a program using a for loop to print all twin primes between 1 and 100. (Twin primes: pairs of prime numbers with a difference of 2, e.g., (3,5), (11,13)).
 
for num in range(2, 100):
     
    for i in range(2, num):
        if num % i == 0:
            break
    else:
         
        for j in range(2, num + 2):
            if (num + 2) % j == 0:
                break
        else:
            print(f"({num}, {num + 2})")

# 7 Write a program that accepts a number from the user and prints whether it is a Harshad number (number divisible by the sum of its digits) using a for loop.
 

num = int(input("Enter a number: "))

sum_digits = 0
for digit in str(num):
    sum_digits += int(digit)

 
if num % sum_digits == 0:
    print(f"{num} is a Harshad number.")
else:
    print(f"{num} is NOT a Harshad number.")

# 8 Write a program to generate Pascal’s Triangle up to n rows using a for loop.
 
n = int(input("Enter number of rows: "))

for i in range(n):
     
    print(" " * (n - i - 1), end="")

     
    val = 1
    for j in range(i + 1):
        print(val, end=" ")
        val = val * (i - j) // (j + 1)  
    print()

# 9 Write a program using a for loop to display the sum of the series: 1² + 2² + 3² + ... + n²
 
n = int(input("Enter the value of n: "))
sum_squares = 0

for i in range(1, n + 1):
    sum_squares += i ** 2

print(f"The sum of squares from 1 to {n} is {sum_squares}.")   

# 10 Write a program that accepts a number from the user and prints whether it is a Strong number (sum of factorials of digits = number itself) using a for loop. Example: 145 => 1! + 4! + 5! = 145

num = int(input("Enter a number: "))
temp = num
sum_factorials = 0

for digit in str(num):
    fact = 1
    for i in range(1, int(digit) + 1):
        fact *= i    # calculate factorial of the digit
    sum_factorials += fact

if sum_factorials == num:
    print(f"{num} is a Strong number.")
else:
    print(f"{num} is NOT a Strong number.")