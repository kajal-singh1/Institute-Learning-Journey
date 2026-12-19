#1. Print alphabet pyramid
# Input is the number of lines

n = int(input('Enter the number of lines: '))

for i in range(1, n + 1):

    # Print spaces
    print('  ' * (n - i), end='')

    # Print alphabets
    for j in range(1, i + 1):
        print(chr(64 + j), end=' ')

    print()

# Example: n = 5
# Output:
#         A
#       A B
#     A B C
#   A B C D
# A B C D E


#2. Find outputs - continue statement

for i in range(1, 8):
    print(i)

    if i % 3 == 0:
        continue
    else:
        print('Sec')

    print('Hello')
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
# Outside loop


#3. Identify error - continue statement

# if ():
#     print('Hyd')
#     continue
#     print('Sec')

# Error: SyntaxError
# Reason: continue can be used only inside a loop.
# It cannot be used directly inside an if block outside a loop.


#4. Find outputs - break statement

for i in range(1, 8):
    print(i)

    if i % 3 == 0:
        break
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
# Outside loop


#5. Identify error - break statement

# if (10, 20, 30):
#     print('Hyd')
#     break
#     print('Sec')

# Error: SyntaxError
# Reason: break can be used only inside a loop.
# The tuple (10, 20, 30) is truthy, but break is outside a loop.


#6. Matchstick game - Computer wins

# Total matchsticks = 21
# User can pick 1, 2, 3 or 4 matchsticks.
# Computer picks in such a way that user and computer
# together pick exactly 5 matchsticks in each round.
# Therefore, computer leaves 1 matchstick for the user.

n = 21

while n > 1:

    pick = int(input('Pick 1, 2, 3 or 4 matchsticks: '))

    # Validate user's input
    while pick < 1 or pick > 4:
        print('Invalid input! Pick between 1 and 4.')
        pick = int(input('Re-enter your choice: '))

    # Subtract user's choice
    n = n - pick

    # Computer picks the remaining number to make total 5
    computer = 5 - pick

    print('Computer picks:', computer)

    # Subtract computer's choice
    n = n - computer

    print('Remaining matchsticks:', n)

print('Only 1 matchstick is left.')
print('You have to pick the last matchstick.')
print('You lose! Computer wins!')