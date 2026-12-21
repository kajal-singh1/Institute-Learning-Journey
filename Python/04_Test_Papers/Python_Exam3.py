# Q1. Prime Divisors of a Number

# Write a Python function that accepts an integer and returns a list of all prime divisors of that number.

# Input:
# Enter the number: 60

# Output:
# [2, 3, 5]


# Q2. GCD of All Elements in a List

# Write a Python function that accepts a list of integers and returns the Greatest Common Divisor (GCD) of all the elements in the list.

# Input:
# Enter the list: [24, 36, 48, 60]

# Output:
# 12


# Q3. Swap First Two Characters of Two Strings

# Write a Python function that accepts two strings and swaps their first two characters. Return the modified strings concatenated with a space between them.

# Input:
# Enter String a: python
# Enter String b: world

# Output:
# wython porld


# Q4. Factorial Series Using Functions

# Write a Python program using two functions:
# 1. factorial(n): Calculates and returns the factorial of a given number.
# 2. print_factorials(n): Prints the factorial of every number from 0 to n.

# Input:
# n = 5

# Output:
# 0 ! = 1
# 1 ! = 1
# 2 ! = 2
# 3 ! = 6
# 4 ! = 24
# 5 ! = 120

#1
def prime_divisors(n):
    divisors = []

    for i in range(2, n+1):
        if n % i == 0:
            count = 0

            for j in range(1, i+1):
                if i % j == 0:
                    count += 1

            if count == 2:
                divisors.append(i)

    return divisors
n = int(input("Enter the number: "))
print(prime_divisors(n))


# 2
import math
def gcd(n):
    result = n[0]
    for i in range(1, len(n)):
        result = math.gcd(result, n[i])
    return result
n = eval(input("Enter the list: "))
print(gcd(n))



#3
def  concat(a,b):
    a_two = a[:2]
    b_two = b[:2]
    a = b_two + a[2:]
    b = a_two + b[2:]
    result = a + ' ' + b
    return result

a = input("Enter String a: ")
b = input("Enter String a: ")
print(concat(a,b))

# #4
def factorial(n):
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    return fact


def print_factorials(n):

    for i in range(n + 1):
        print(i, "! =", factorial(i))


print_factorials(5)