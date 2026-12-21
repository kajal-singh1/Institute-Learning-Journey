# Q1. Alphabet Pattern Printing

# Write a Python program to print an alphabet pattern based on the number of rows entered by the user. The pattern should display alphabets in increasing order on the left side and decreasing order on the right side, with spaces in between.

# Input:
# Enter the number of lines: 5

# Output:
# A B C D E D C B A
# A B C D   C B A
# A B C     B A
# A B       A
# A


# Q2. Fibonacci Series and Sum of Alternate Terms

# Write a Python program to generate the Fibonacci series for n terms. Store all generated Fibonacci values in a list and calculate the sum of alternate-position terms, starting from the first term.

# Input:
# How many terms: 7

# Output:
# List of Fibonacci values: [0, 1, 1, 2, 3, 5, 8]
# Sum of alternate-position terms: 12


# Q3. Income Tax Calculation Using Match-Case

# Write a Python program to calculate income tax based on the following income slabs using match-case:

# - Income up to 3,00,000: No tax
# - Income from 3,00,001 to 6,00,000: 5%
# - Income from 6,00,001 to 9,00,000: 10% (plus 15,000)
# - Income from 9,00,001 to 12,00,000: 15% (plus 45,000)
# - Income above 12,00,000: 20% (plus 90,000)

# Input:
# Enter the income: 800000

# Output:
# Tax: 35000


# Q4. Display Characters Using Positive and Negative Indexing

# Write a Python program to accept a string from the user and display each character along with its positive index and negative index separately.

# Input:
# Enter the name: Python

# Output:
# Character at index 0: P
# Character at index 1: y
# Character at index 2: t
# Character at index 3: h
# Character at index 4: o
# Character at index 5: n
# Character at index -1: n
# Character at index -2: o
# Character at index -3: h
# Character at index -4: t
# Character at index -5: y
# Character at index -6: P


#1
n = int(input("Enter the number of lines: "))

for i in range(n):

    for j in range(n-i):
        print(chr(65+j), end=" ")
    for j in range(2*i-1):
        print(" ", end=" ")
    start = n-i-1 if i>0 else n-2

    for j in range(start, -1, -1):
        print(chr(65+j), end=" ")
    print()

#2
n = int(input("How many terms: "))

a,b = 0, 1
lst = []
total = 0

for i in range(n):
    lst.append(a)

    if i%2 == 0:
        total += a

    a,b = b, a+b

print(f"List of Fibonacci values: {lst}")
print(f"Sum of alternate-position terms: {total}")

#3
income = int(input("Enter the income: "))

match income:

    case n if n <= 300000:
        tax = 0
    case n if n <= 600000:
        tax = (n-300000) * 5//100
    case n if n <= 900000:
        tax = 15000 + (n-600000) * 10 // 100
    case n if n <= 1200000:
        tax = 45000 + (n-900000) * 15 // 100
    case _:
        tax = 90000 + (n-1200000) * 20 // 100

print("Tax: ", tax)

#4
name = input("Enter the name: ")

for i in range(len(name)):
    print(f"Character at index {i}: {name[i]}")
for i in range(-1, -len(name)-1, -1):
    print(f"Character at index {i}: {name[i]}")