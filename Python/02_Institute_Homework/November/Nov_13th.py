#1 Write a program to determine area and perimeter of rectangle

l = float(input("Enter the length value: "))
b = float(input("Enter the breadth value: "))

area = l * b
perimeter = 2 * (l + b)

print(f"Area: {area}")
print(f"Perimeter: {perimeter}")


#2 Write a program to determine volume of a sphere

import math

r = float(input("Enter the radius value: "))

volume = (4 / 3) * math.pi * (r ** 3)

print(f"Volume: {volume:.2f}")


#3 Write a program to determine simple interest and compound interest

p = float(input("Enter principal: "))
t = float(input("Enter time in years: "))
r = float(input("Enter rate of interest: "))

si = (p * t * r) / 100
ci = p * (1 + r / 100) ** t - p

print(f"Simple Interest: {si:.2f}")
print(f"Compound Interest: {ci:.2f}")


#4 Write a program to add, subtract, multiply and divide two complex numbers

c1 = complex(input("Enter the 1st complex value: "))
c2 = complex(input("Enter the 2nd complex value: "))

print(f"Sum: {c1 + c2}")
print(f"Difference: {c1 - c2}")
print(f"Product: {c1 * c2}")
print(f"Division: {c1 / c2}")


#5 Write a program to determine sum, difference, product, quotient,
# remainder, largest, smallest, square root, power, GCD and factorial

import math

num1 = int(input("Enter the 1st value: "))
num2 = int(input("Enter the 2nd value: "))

print(f"Sum: {num1 + num2}")
print(f"Difference: {num1 - num2}")
print(f"Product: {num1 * num2}")
print(f"Quotient: {num1 / num2:.2f}")
print(f"Remainder: {num1 % num2}")
print(f"Largest: {max(num1, num2)}")
print(f"Smallest: {min(num1, num2)}")
print(f"Square root of first input: {math.sqrt(num1):.2f}")
print(f"Power: {num1 ** num2}")
print(f"GCD: {math.gcd(num1, num2)}")
print(f"Factorial of first input: {math.factorial(num1)}")


#6 Swap values of two objects using 3rd object

x = input("Enter the 1st input: ")
y = input("Enter the 2nd input: ")

temp = x
x = y
y = temp

print(f"x: {x}")
print(f"y: {y}")


#7 Swap values of two objects without using 3rd reference
# Hint: One addition and two subtractions

x = int(input("Enter the 1st input: "))
y = int(input("Enter the 2nd input: "))

x = x + y
y = x - y
x = x - y

print(f"x: {x}")
print(f"y: {y}")


#8 Swap values of two objects without using 3rd reference
# Hint: One multiplication and two divisions

x = float(input("Enter the 1st input: "))
y = float(input("Enter the 2nd input: "))

# Both inputs must be non-zero
if x != 0 and y != 0:
    x = x * y
    y = x / y
    x = x / y

    print(f"x: {x}")
    print(f"y: {y}")
else:
    print("Both inputs must be non-zero")


#9 Tricky program: Swap any two objects in a single statement

x = int(input("Enter the 1st input: "))
y = input("Enter the 2nd input: ")

x, y = y, x

print(f"x: {x}")
print(f"y: {y}")


#10 Determine largest of three inputs without using max()
# Use nested ternary operator

input1 = eval(input("Enter the 1st input: "))
input2 = eval(input("Enter the 2nd input: "))
input3 = eval(input("Enter the 3rd input: "))

largest = input1 if (input1 >= input2 and input1 >= input3) else (
    input2 if input2 >= input3 else input3
)

print(f"Largest input: {largest}")


#11 Print '>', '<' or '=' by comparing two inputs
# Use nested ternary operator

input1 = eval(input("Enter the 1st input: "))
input2 = eval(input("Enter the 2nd input: "))

com = '>' if input1 > input2 else ('<' if input1 < input2 else '=')

print(f"Comparison result: {com}")


#12 Print 1 if input is positive, -1 if negative and 0 if zero
# Use nested ternary operator

num = float(input("Enter the number: "))

result = 1 if num > 0 else (-1 if num < 0 else 0)

print(f"Result: {result}")


#13 Test whether a number is even or odd
# Use ternary operator

num = int(input("Enter the number: "))

result = 'Even' if num % 2 == 0 else 'Odd'

print(f"Result: {result}")


#14 Identify error: else without if

# else:
#     print('else suite')
# print('Outside')

# Error: SyntaxError
# An else statement must be preceded by an if statement.


#15 Identify error: Missing colon after if condition

# if 9 > 5
#     print('Hello')
# print('Bye')

# Error: SyntaxError
# Correct code:

if 9 > 5:
    print('Hello')
print('Bye')


#16 Identify error: Missing colon after else

# if 9 > 12:
#     print('Hyd')
# else
#     print('Sec')

# Error: SyntaxError
# Correct code:

if 9 > 12:
    print('Hyd')
else:
    print('Sec')


#17 Identify error: Missing indentation

# if (10, 20, 15):
# print('Hyd')
# else:
# print('Sec')

# Error: IndentationError
# Correct code:

if (10, 20, 15):
    print('Hyd')
else:
    print('Sec')


#18 Identify error: Incorrect indentation of else

# if ():
#     print('Hyd')
#     else:
#         print('Sec')
# print('Bye')

# Error: IndentationError
# Correct code:

if ():
    print('Hyd')
else:
    print('Sec')
print('Bye')


#19 Identify error: Curly braces cannot be used as block delimiters

# if {}:
# {
#     print('One')
#     print('Two')
#     print('Three')
# }
# else:
# {
#     print('Four')
#     print('Five')
#     print('Six')
# }

# Error: SyntaxError
# Correct code:

if {}:
    print('One')
    print('Two')
    print('Three')
else:
    print('Four')
    print('Five')
    print('Six')

print('Bye')


#20 Identify error: Nested if statements

# Original code has incorrect indentation.
# Correct code:

if ():
    print('One')
    print('Two')
    print('Three')
else:
    if []:
        print('Four')
        print('Five')
        print('Six')
    else:
        if {}:
            print('Seven')
            print('Eight')
            print('Nine')
        else:
            print('Hyd')
            print('Sec')
            print('Cyb')

print('Bye')


#21 Write a program to determine whether a number is even or odd
# Using if statement

a = int(input("Enter the number: "))

if a % 2 == 0:
    print("Even")
else:
    print("Odd")


#22 Find outputs

if ():
    print('Hyd')
    print('Sec')
    print('Cyb')
else:
    print('One')
    print('Two')
    print('Three')

print('Bye')

# Output:
# One
# Two
# Three
# Bye


#23 Find outputs

if {10: 20, 30: 40}:
    print('Hyd')
    print('Sec')
    print('Cyb')

print('Bye')

# Output:
# Hyd
# Sec
# Cyb
# Bye


#24 Find outputs

if {}:
    print('Hyd')
    print('Sec')
    print('Cyb')

print('Bye')

# Output:
# Bye


#25 Print month name for input month number using if and elif

month = int(input("Enter the month number: "))

if month == 1:
    print("January")
elif month == 2:
    print("February")
elif month == 3:
    print("March")
elif month == 4:
    print("April")
elif month == 5:
    print("May")
elif month == 6:
    print("June")
elif month == 7:
    print("July")
elif month == 8:
    print("August")
elif month == 9:
    print("September")
elif month == 10:
    print("October")
elif month == 11:
    print("November")
elif month == 12:
    print("December")
else:
    print("Invalid Input")


#26 Print digit in words using else and if (Do not use elif)

num = int(input("Enter the number: "))

if num == 0:
    print("Zero")
else:
    if num == 1:
        print("One")
    else:
        if num == 2:
            print("Two")
        else:
            if num == 3:
                print("Three")
            else:
                if num == 4:
                    print("Four")
                else:
                    if num == 5:
                        print("Five")
                    else:
                        if num == 6:
                            print("Six")
                        else:
                            if num == 7:
                                print("Seven")
                            else:
                                if num == 8:
                                    print("Eight")
                                else:
                                    if num == 9:
                                        print("Nine")
                                    else:
                                        print("Invalid Input")


#27 Test whether a year is a leap year or not

year = int(input("Enter the year: "))

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")


#28 Determine the position of a point (x, y)

x = float(input("Enter the x-coordinate: "))
y = float(input("Enter the y-coordinate: "))

if x > 0 and y > 0:
    print("1st Quadrant")
elif x < 0 and y > 0:
    print("2nd Quadrant")
elif x < 0 and y < 0:
    print("3rd Quadrant")
elif x > 0 and y < 0:
    print("4th Quadrant")
elif x != 0 and y == 0:
    print("X-axis")
elif x == 0 and y != 0:
    print("Y-axis")
else:
    print("Origin")


#29 Determine largest of three numbers using if and else

a = float(input("Enter the 1st number: "))
b = float(input("Enter the 2nd number: "))
c = float(input("Enter the 3rd number: "))

if a >= b and a >= c:
    largest = a
else:
    if b >= c:
        largest = b
    else:
        largest = c

print(f"Largest number: {largest}")


#30 Convert Celsius temperature to Fahrenheit and vice versa

print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = int(input("Enter your choice: "))

if choice == 1:
    temp = float(input("Enter temperature in Celsius: "))
    fahrenheit = (1.8 * temp) + 32
    print(f"Temperature in Fahrenheit: {fahrenheit:.2f}")

elif choice == 2:
    temp = float(input("Enter temperature in Fahrenheit: "))
    celsius = (temp - 32) / 1.8
    print(f"Temperature in Celsius: {celsius:.2f}")

else:
    print("Invalid Choice")