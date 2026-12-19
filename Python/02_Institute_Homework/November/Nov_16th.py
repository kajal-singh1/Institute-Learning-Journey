#1 Write a program to determine largest, smallest and middle of three numbers
# Do not use else and elif

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))

maximum = a

if b > maximum:
    maximum = b

if c > maximum:
    maximum = c

minimum = a

if b < minimum:
    minimum = b

if c < minimum:
    minimum = c

middle = (a + b + c) - (maximum + minimum)

print(f"Maximum: {maximum}")
print(f"Minimum: {minimum}")
print(f"Middle: {middle}")


#2 Write a program to determine whether three sides form a triangle
# Find area of equilateral triangle
# Find perimeter of isosceles triangle
# Find both area and perimeter of scalene triangle

import math

a = float(input("Enter the first side: "))
b = float(input("Enter the second side: "))
c = float(input("Enter the third side: "))

if a > 0 and b > 0 and c > 0 and (a + b) > c and (b + c) > a and (c + a) > b:

    if a == b == c:
        print("Equilateral Triangle")

        area = (math.sqrt(3) / 4) * (a ** 2)
        print(f"Area: {area:.2f}")

    elif a == b or b == c or c == a:
        print("Isosceles Triangle")

        perimeter = a + b + c
        print(f"Perimeter: {perimeter}")

    else:
        print("Scalene Triangle")

        s = (a + b + c) / 2
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))
        perimeter = a + b + c

        print(f"Area: {area:.2f}")
        print(f"Perimeter: {perimeter}")

else:
    print("Not a Triangle")


#3 Determine whether a point lies inside, outside or on a circle
# Centre of circle is origin

import math

x, y = eval(input("Enter the point as (x, y): "))
r = float(input("Enter the radius of circle: "))

if r < 0:
    print("Radius cannot be negative")

else:
    distance = math.sqrt(x ** 2 + y ** 2)

    if distance > r:
        print("Outside the circle")

    elif distance < r:
        print("Inside the circle")

    else:
        print("On the circle")


#4 Find outputs - match statement

m = 4

match m:
    case 1:
        print('One')
    case 2:
        print('Two')
    case 3:
        print('Three')

print('Bye')

# Output:
# Bye


#5 Identify error - Default case must be last

# i = 2
# match i:
#     case 1:
#         print('One')
#     case _:
#         print('None of the above')
#     case 2:
#         print('Two')
# print('Bye')

# Error:
# SyntaxError: wildcard pattern makes remaining patterns unreachable

# Correct code:

i = 2

match i:
    case 1:
        print('One')
    case 2:
        print('Two')
    case _:
        print('None of the above')

print('Bye')


#6 Find outputs - Duplicate wildcard cases

# m = 2
# match m:
#     case 1:
#         print('One')
#     case _:
#         print('Hello')
#     case _:
#         print('Bye')
# print('End')

# Error:
# SyntaxError: wildcard pattern makes remaining patterns unreachable

# Correct code:

m = 2

match m:
    case 1:
        print('One')
    case _:
        print('Hello')

print('End')


#7 Find outputs - Duplicate literal cases

m = 1

match m:
    case 1:
        print('Hyd')
    case 1:
        print('Sec')
    case 1:
        print('Cyb')

print('Bye')

# Output:
# Hyd
# Bye


#8 Find outputs - Match character

ch = 'B'

match ch:
    case 'A':
        print('Apple')
    case 'B':
        print('Book')
    case 'C':
        print('Cafe')
    case _:
        print('None of the above')

print('Bye')

# Output:
# Book
# Bye


#9 Find outputs - Multiple values in match

x = eval(input('Enter any number: '))

match x:
    case 7 | -6 | 0:
        print('Hyd')
        print('Sec')
        print('Cyb')

    case -10 | 15:
        print('One')
        print('Two')
        print('Three')

    case _:
        print('India')
        print('China')
        print('USA')

print('Bye')

# Expected outputs:
# Input -6:
# Hyd
# Sec
# Cyb
# Bye

# Input 15:
# One
# Two
# Three
# Bye

# Input 10.8:
# India
# China
# USA
# Bye

# Input 0:
# Hyd
# Sec
# Cyb
# Bye

# Input -10:
# One
# Two
# Three
# Bye

# Input 7:
# Hyd
# Sec
# Cyb
# Bye


#10 Find outputs - Match point using patterns

tpl = eval(input('Enter a point in the form of (x, y): '))

match tpl:
    case (0, 0):
        print('Origin')

    case (0, y):
        print('Y-axis')

    case (x, 0):
        print('X-axis')

    case (x, y):
        print('Quadrant')

    case _:
        print('Not a point')

# Expected outputs:
# Input (-10, -20)  -> Quadrant
# Input (10, 0)     -> X-axis
# Input (0, -20)    -> Y-axis
# Input (0, 0)      -> Origin
# Input (10, 20, 30)-> Not a point
# Input [10, 20]    -> Quadrant
# Input [0, -25]    -> X-axis
# Input ()          -> Not a point
# Input {10, 20}    -> Not a point
# Input (25,)       -> Not a point
# Input {10: 20}    -> Not a point


#11 Write a program to determine whether a number is even or odd
# Using if statement

num = int(input("Enter the number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


#12 Write a program to determine roots of a quadratic equation
# Equation: ax^2 + bx + c = 0
# a must not be zero

import math

a = float(input("Enter the value of a: "))
b = float(input("Enter the value of b: "))
c = float(input("Enter the value of c: "))

if a == 0:
    print("Not a quadratic equation")

else:
    disc = b ** 2 - 4 * a * c

    print(f"Discriminant: {disc}")

    if disc > 0:
        print("Roots are real and distinct")

        root1 = (-b + math.sqrt(disc)) / (2 * a)
        root2 = (-b - math.sqrt(disc)) / (2 * a)

        print(f"Root 1: {root1:.2f}")
        print(f"Root 2: {root2:.2f}")

    elif disc == 0:
        print("Roots are real and same")

        root = -b / (2 * a)

        print(f"Root: {root:.2f}")

    else:
        print("Roots are complex or imaginary")

        real = -b / (2 * a)
        imag = math.sqrt(-disc) / (2 * a)

        root1 = complex(real, imag)
        root2 = complex(real, -imag)

        print(f"Root 1: {root1}")
        print(f"Root 2: {root2}")