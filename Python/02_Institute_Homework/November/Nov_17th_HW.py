#1 Tricky Program: Determine electricity bill amount using match-case
# Input: Number of units
# Do not use if-else
units = int(input("Enter the number of units: "))
match units:

    case n if 0 <= n <= 99:
        bill = 3 * n

    case n if 100 <= n <= 199:
        bill = (100 * 3) + ((n - 100) * 3.50)

    case n if 200 <= n <= 399:
        bill = (100 * 3) + (100 * 3.50) + ((n - 200) * 4)

    case n if 400 <= n <= 699:
        bill = (100 * 3) + (100 * 3.50) + (200 * 4) + ((n - 400) * 4.50)

    case n if n >= 700:
        bill = (100 * 3) + (100 * 3.50) + (200 * 4) + (300 * 4.50) + ((n - 700) * 5)

    case _:
        bill = None
        print("Invalid Input")

if bill is not None:
    print(f"Bill Amount: Rs. {bill:.2f}")


#2 Write a program to print Fibonacci series up to x
# Use while loop
x = int(input("Enter the limit: "))
a = 0
b = 1

print("Fibonacci Series:")

while a <= x:
    print(a, end=' ')
    a, b = b, a + b

print()


#3 Find outputs
while True:
#     print('Hello')
# print('Bye')

# Output:
# Hello
# Hello
# Hello
# ... (Infinite loop)
# Bye will never execute.


#4 Find outputs
# while False:
    print('Hello')
print('Bye')
# Output:
# Bye


#5 Print each element of a list using for loop
for i in [10, 20, 15, 18]:
    print(i)


#6 Print each character of a string using for loop
for i in 'Hyd':
    print(i)


#7 Print each element of range(5) using for loop

for i in range(5):
    print(i)


#8 Find outputs: Dictionary keys, values and items
a = {10: 20, 30: 40, 50: 60}

for x in a.keys():
    print(x, end='\t')
print()

for x in a.values():
    print(x, end='\t')
print()

for x in a.items():
    print(x, end='\t')
print()

for x in a:
    print(x, end='\t')
print()

# Output:
# 10    30    50
# 20    40    60
# (10, 20)    (30, 40)    (50, 60)
# 10    30    50


#9 Find outputs: Unpacking dictionary keys
a = {'AB': 20, 'CD': 40, 'EF': 60}

for x, y in a.items():
    print(x, y, sep='...')
print()

for x, y in a:
    print(x, y, sep='...')
print()

# Output:
# AB...20
# CD...40
# EF...60
#
# A...B
# C...D
# E...F


#10 Identify error: Unpacking dictionary keys
# for x, y in {'AB': 20, 'CDE': 40, 'FGHI': 60}:
#     print(x, y, sep='...')

# Error:
# ValueError: too many values to unpack (expected 2)
# The key 'CDE' has 3 characters and 'FGHI' has 4 characters.


#11 Find outputs: Extended unpacking
for x, *y in {'AB': 20, 'CDE': 40, 'FGHI': 60}:
    print(x, y, sep='...')

# Output:
# A...['B']
# C...['D', 'E']
# F...['G', 'H', 'I']


#12 Identify error: Integer is not iterable
# for x in 123:
#     print(x)

# Error:
# TypeError: 'int' object is not iterable


#13 Find outputs: Empty iterables and range
for x in ():
    print(x)

for x in []:
    print(x)

for x in {}:
    print(x)

for x in set():
    print(x)

for x in '':
    print(x)

for x in range(10, 10):
    print(x)

# Output:
# No output because all these iterables are empty.


#14 Identify error: range() without arguments
# for x in range():
#     print(x)

# Error:
# TypeError: range expected at least 1 argument, got 0


#15 Identify error: Integer is not iterable
# for x in (25):
#     print(x)

# Error:
# TypeError: 'int' object is not iterable
# (25) is an integer, not a tuple.
# (25,) is a single-element tuple.


#16 Write a program to print first 20 even numbers
n = 20

print("First 20 even numbers:")

for i in range(1, n + 1):
    print(2 * i, end=' ')

print()


#17 Write a program to print first 20 odd numbers
n = 20

print("First 20 odd numbers:")

for i in range(1, n + 1):
    print(2 * i - 1, end=' ')

print()


#18 Write a program to print natural numbers from 1 to n
n = int(input("Enter the value of n: "))

for i in range(1, n + 1):
    print(i, end=' ')

print()


#19 Write a program to print numbers 10, 9, 8, ... 1
n = 10

for i in range(n, 0, -1):
    print(i, end=' ')

print()


#20 Write a program to print uppercase and lowercase alphabets
print("Uppercase Alphabets:")

for i in range(65, 91):
    print(chr(i), end=' ')

print()

print("Lowercase Alphabets:")

for i in range(97, 123):
    print(chr(i), end=' ')

print()


#21 Nested Loop Demo Program
for i in range(1, 4):
    for j in range(1, 5):
        print(i, j)

    print('Hello')

print('Bye')


#22 Find outputs: Nested loops with same variable name
for i in range(3):
    for i in range(5):
        pass

    print(i)

# Output:
# 4
# 4
# 4