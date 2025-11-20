"""
Name - Siddhi Rathore
Batch -
"""
#basic if - else problem
# 1 Write a program to check whether a number is positive,negative, or zero.
a = float(input("Enter the number: "))
if a>0:
    print("The number is positive ")
elif a<0:
    print("The number is Negative")
else:
     print("The number is zero ")

# 2 Write a program to check weather a number is even or odd
num = int(input("Enter the number: "))
i = num%2
if(i==0):
    print("EVEN")
else:
    print("ODD")

# 3 Write a program to check if a given year is a leap year or not
year = int(input("Enter the year: "))
if( year%100!=0 & year%4==0 ) or (year%400==0):
    print("Leap Year")
 
else:
    print(" Not a Leap Year")

# 4 WAP to find a greatest number    
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
if(num1>num2 ):
    print("First number is largest")
else:
    print("Second number is larget")

# 5WAP  to check whether a person is eligible to vote
age = int(input("Enter the Age: "))
if(age>=18):
    print("Eligible for Vote")
else:
    print("Cannot Eligible for Vote")
     
# 6 WAP to check whether a given charecter is a vowel or consonant
char = str(input("Enter the Character: "))
if char in ["a","e","i","u","o"]:
    print("Vowel")
else:
    print("Consonant")

# WAp to check the no. is divisible by 5 or not
num = int(input("Enter the number: "))
if(num%5==0):
    print("Divisible by 5")
else:
    print("Not Divisible by 5")

#WAP to determine whether a given number is a single digit, tow digit, or more than two-digit number
num = int(input("Enter the number: "))
if -9 <= num <= 9:
    print("Single-digit number")
elif -99 <= num <= 99:
    print("Two-digit number")
else:
    print("More then tow-digit number")

# WAP to check whether the student is pass or fail
marks = int(input("Enter the Marks: "))
if(marks>=40):
    print("PASS")
else:
    print("FAIL")

#WAP to find whether the number is a multiple by 3 and 7
num = int(input("Enter the Number: "))
if num % 3 == 0 and num % 7 == 0:
    print(f"{num} is a multiple of both 3 and 7")
else:
    print(f"{num} is NOT a multiple of both 3 and 7")

