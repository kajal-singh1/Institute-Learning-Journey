#1. Electricity bill using match-case (without if-else)
units = int(input('Enter units: '))

match units // 100:
    case 0:  # 0 to 99 units
        cost = units * 3.00

    case 1:  # 100 to 199 units
        cost = 100 * 3.00 + (units - 100) * 3.50

    case 2 | 3:  # 200 to 399 units
        cost = 100 * 3.00 + 100 * 3.50 + (units - 200) * 4.00

    case 4 | 5 | 6:  # 400 to 699 units
        cost = 100 * 3.00 + 100 * 3.50 + 200 * 4.00 + (units - 400) * 4.50

    case _:  # 700 units and above
        cost = 100 * 3.00 + 100 * 3.50 + 200 * 4.00 + 300 * 4.50 + (units - 700) * 5.00

print('Bill amount:', cost)


#2. Print first n terms of Fibonacci series
n = int(input('Enter n value: '))

a, b = 0, 1

for i in range(n):
    print(a, end=' ')
    a, b = b, a + b

# Example: n = 6
# Output: 0 1 1 2 3 5


#3. Print each list element and its index using indexed for loop
a = [25, 10.8, 'Hyd', True]

for i in range(len(a)):
    print(i, a[i])


#4. Print each list element using for-each loop
for x in a:
    print(x)


#5. Print each element and its index using for-each loop (without 2nd variable)
for x in a:
    print(x, a.index(x))

# Note: If duplicate elements exist, index() returns the first matching index.


#6. Print list elements in reverse order without slicing
a = [25, 10.8, 'Hyd', True]

for i in range(1, len(a) + 1):
    print(a[-i])


#7. Print list elements in reverse order using indexed for loop
for i in range(len(a) - 1, -1, -1):
    print(a[i])


#8. Print list elements in reverse order using for-each loop
# Without 2nd variable and slicing
for x in reversed(a):
    print(x)

# Note: reversed() gives elements in reverse order.


#9. Add two lists and store results in a third list (indexed for loop)
a = [10, 20, 15, 18]
b = [30, 40, 35, 12]
c = []

for i in range(len(a)):
    c.append(a[i] + b[i])

print('3rd list:', c)
# Output: [40, 60, 50, 30]


#10. Add two lists using for-each loop (without 2nd variable)
a = [10, 20, 15, 18]
b = [30, 40, 35, 12]
c = []

for x in a:
    c.append(x + b[a.index(x)])

print('3rd list:', c)

# Note: This works correctly only when a has no duplicate elements.
# A better approach is to use zip(), but that uses two variables.


#11. Print list elements from indexes 2 to 4 using indexed for loop
a = [25, 10.8, 'Hyd', True, 3 + 4j, None, 'Sec']

for i in range(2, 5):
    print(a[i])


#12. Print list elements from indexes 2 to 4 using for-each loop
# Without 2nd variable and slicing
a = [25, 10.8, 'Hyd', True, 3 + 4j, None, 'Sec']

for x in a:
    if a.index(x) in range(2, 5):
        print(x)

# Note: This method can give incorrect results if duplicate elements exist.


#13. Tricky program - Find the outputs
a = [10, 20, 15, 18]

for i in range(len(a)):
    a[i] += 1

print('a:', a)
# Output: a: [11, 21, 16, 19]


#14. Tricky program - Find the outputs
b = [10, 20, 15, 18]

for x in b:
    x += 1

print('b:', b)
# Output: b: [10, 20, 15, 18]
# Reason: x is a separate variable; changing it does not modify the list.


#15. Sum of 1.1 + 2.2 + 3.3 + ... n terms
n = int(input('Enter number of terms: '))
total = 0

for i in range(1, n + 1):
    total += 1.1 * i

print('Sum:', round(total, 2))


#16. Sum of first 20 even numbers
total = 0

for i in range(1, 21):
    total += 2 * i

print('Sum of even numbers:', total)
# Output: 420


#17. Sum of first 20 odd numbers
total = 0

for i in range(1, 21):
    total += 2 * i - 1

print('Sum of odd numbers:', total)
# Output: 400


#18. Sum of 1 + 2 + 3 + ... + n without using formula
n = int(input('Enter n value: '))
total = 0

for i in range(1, n + 1):
    total += i

print('Sum:', total)


#19. Print full pyramid
n = 5

for i in range(1, n + 1):

    # Print spaces
    for j in range(n - i):
        print(' ', end='')

    # Print stars
    for k in range(2 * i - 1):
        print('*', end='')

    print()

# Output:
#     *
#    ***
#   *****
#  *******
# *********


#20. Add two lists and store results in a third list
a = [10, 20, 15, 18]
b = [30, 40, 35, 12, 100, 200, 300]
c = []

for i in range(len(a)):
    c.append(a[i] + b[i])

print('3rd list:', c)
# Output: [40, 60, 50, 30]
# Extra elements in the second list are ignored.