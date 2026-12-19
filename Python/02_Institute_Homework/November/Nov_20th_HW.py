#1. Find outputs - pass statement

for i in range(1, 8):
    print(i)

    if i % 3 == 0:
        pass
        print('Hyd')
    else:
        print('Sec')

    print('Hello')

print('Outside loop')

# Output:
# 1
# Sec
# Hello
# 2
# Sec
# Hello
# 3
# Hyd
# Hello
# 4
# Sec
# Hello
# 5
# Sec
# Hello
# 6
# Hyd
# Hello
# 7
# Sec
# Hello
# Outside loop


#2. Find outputs - exit() function

for i in range(1, 8):
    print(i)

    if i % 3 == 0:
        exit()
    else:
        print('Sec')

    print('Hello')

print('Outside loop')

# Output:
# 1
# Sec
# Hello
# 2
# Sec
# Hello
# 3
# Reason: exit() terminates the entire program.
# Outside loop is not executed.


#3. Search for a number in Fibonacci series without printing the series

n = int(input('Enter the number: '))

a, b = 0, 1

while a <= n:
    if n == a:
        print('Found')
        break

    a, b = b, a + b

else:
    print('Not Found')

# Example 1:
# Input: 10
# Output: Not Found

# Example 2:
# Input: 21
# Output: Found


#4. Find outputs - for loop with continue and else

for i in range(1, 8):
    print(i)

    if i % 3 == 0:
        continue
    else:
        print('Sec')

    print('Hello')

else:
    print('else suite')

print('Outside loop')

# Output:
# 1
# Sec
# Hello
# 2
# Sec
# Hello
# 3
# 4
# Sec
# Hello
# 5
# Sec
# Hello
# 6
# 7
# Sec
# Hello
# else suite
# Outside loop


#5. Find outputs - for loop with break and else

for i in range(1, 8):
    print(i)

    if i % 3 == 0:
        break
    else:
        print('Sec')

    print('Hello')

else:
    print('else suite')

print('Outside loop')

# Output:
# 1
# Sec
# Hello
# 2
# Sec
# Hello
# 3
# Outside loop

# Note: Loop else does not execute when break is used.


#6. Find outputs - break condition is never satisfied

for i in range(1, 8):
    print(i)

    if i == 8:
        break
    else:
        print('Sec')

    print('Hello')

else:
    print('else suite')

print('Outside loop')

# Output:
# 1
# Sec
# Hello
# 2
# Sec
# Hello
# 3
# Sec
# Hello
# 4
# Sec
# Hello
# 5
# Sec
# Hello
# 6
# Sec
# Hello
# 7
# Sec
# Hello
# else suite
# Outside loop


#7. Search for an element in a list without using in operator
# Assume there are no duplicates.

list1 = [10, 20, 15, 12, 18]

s = int(input('Enter the element to be searched: '))

for i in range(len(list1)):
    if s == list1[i]:
        print(f'Found at index {i}')
        break
else:
    print('Not Found')

# Example 1:
# Input: 15
# Output: Found at index 2

# Example 2:
# Input: 19
# Output: Not Found


#8. Search for an element and find the number of occurrences

l2 = [10, 20, 15, 12, 18, 15, 19, 14, 15, 14]

e = int(input('Enter the number to be searched: '))

counter = 0

for i in range(len(l2)):
    if e == l2[i]:
        print(f'{e} is found at index {i}')
        counter += 1

if counter > 0:
    print(f'{e} is found {counter} times')
else:
    print('Not Found')

# Input: 15
# Output:
# 15 is found at index 2
# 15 is found at index 5
# 15 is found at index 8
# 15 is found 3 times


#9. Walrus operator (:=) demonstration

print(a := 25)       # 25
# print(a = 25)       # SyntaxError: assignment cannot be used here

print(a)             # 25

print(a := 6 + 7)    # 13
print(a)             # 13

print((a := 6) + 7)  # 13
print(a)             # 6

# print((a = 6) + 7)  # SyntaxError


#10. Find outputs - assignment and walrus operator

a = 0

if a == 0:
    print('Hyd')
else:
    print('Sec')

if b := 0:
    print('Hyd')
else:
    print('Sec:', b)

# if c = 0:
#     print('Hyd')
# else:
#     print('Sec')

# Output:
# Hyd
# Sec: 0

# Note:
# a == 0 is a comparison.
# b := 0 assigns 0 to b and also returns 0.
# Since 0 is False, the else block executes.
# c = 0 inside an if condition causes SyntaxError.


#11. Determine average of inputs terminated with Ctrl + Z
# Without walrus operator

total = 0
ctr = 0

try:
    while True:
        x = eval(input('Enter a value (Ctrl + Z to stop): '))
        total += x
        ctr += 1

except EOFError:
    if ctr > 0:
        print('Average:', total / ctr)
    else:
        print('No inputs were entered.')

# Example inputs:
# 25
# 10.8
# True
# Ctrl + Z, then Enter on Windows

# Calculation:
# Total = 25 + 10.8 + 1 = 36.8
# Count = 3
# Average = 36.8 / 3 = 12.2666666667

# Note:
# Ctrl + Z is used to signal end of input on Windows.
# Ctrl + D is used on Unix/Linux and macOS.
# input() raises EOFError when the input stream ends.


#12. Function demonstration

def f1():
    print('Function of prog7a')

#13. del operator demonstration
a = 25
print(a)       # 25
del a          # Delete variable a
# print(a)     # NameError: name 'a' is not defined


#14. Find outputs - Multiple variables
a = b = c = 25
print(a, b, c)     # 25 25 25
del a              # Delete variable a
print(b, c)        # 25 25
# print(a)         # NameError: name 'a' is not defined
del b
print(c)           # 25
# print(b)         # NameError: name 'b' is not defined
del c
# print(c)         # NameError: name 'c' is not defined


#15. Can multiple objects be deleted using the same del operator?
a, b, c = 25, 10.8, 'Hyd'
print(a, b, c)     # 25 10.8 Hyd
del a, b, c        # Delete all three variables
# print(a)         # NameError
# print(b)         # NameError
# print(c)         # NameError


#16. Find outputs - Deleting list elements and list variable
a = [10, 20, 15, 18]
print(a)           # [10, 20, 15, 18]
del a[2]           # Delete element at index 2 (15)
print(a)           # [10, 20, 18]
del a              # Delete the entire list variable
# print(a)         # NameError: name 'a' is not defined
# print(a[0])      # NameError: name 'a' is not defined


#17. Find outputs - Deleting tuple elements and tuple variable
a = (10, 20, 15, 18)
print(a)           # (10, 20, 15, 18)
print(a[0])        # 10
# del a[2]         # TypeError: tuple does not support item deletion
del a              # Delete the entire tuple variable
# print(a)         # NameError: name 'a' is not defined
# print(a[0])      # NameError: name 'a' is not defined