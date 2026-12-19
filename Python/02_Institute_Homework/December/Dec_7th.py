# ============================================================
#1. INPUT FUNCTION AND EVAL()
# ============================================================

a = input('Enter list : ')     # Input: [25, 10.8, 'Hyd', True]
print(type(a))                 # <class 'str'>
print(a)                       # [25, 10.8, 'Hyd', True]

b = eval(a)                    # Converts string representation into actual list
print(b)                       # [25, 10.8, 'Hyd', True]
print(type(b))                 # <class 'list'>


# ============================================================
#2. LIST CONCATENATION
# ============================================================

a = [10, 20, 15, 18]
b = [100, 200, 150]

print(a + b)                   # [10, 20, 15, 18, 100, 200, 150]
# Lists can be concatenated using +.

# print(a + 5)                 # TypeError: List cannot be added to an integer.
# print(a + '5')               # TypeError: List cannot be added to a string.
# print([10, 20] + (30, 40))   # TypeError: List and tuple cannot be concatenated.


# ============================================================
#3. LIST PACKING
# ============================================================

a = 25
b = 10.8
c = 'Hyd'
d = True

e = [a, b, c, d]               # Packs different values into one list.
print(e)                       # [25, 10.8, 'Hyd', True]
print(type(e))                 # <class 'list'>


# ============================================================
#4. COUNT POSITIVE, NEGATIVE AND ZERO ELEMENTS
# ============================================================

def count(a):
    p = n = z = 0              # Initialize three counters.

    for num in a:              # Visit every element in the list.
        if num > 0:
            p += 1             # Increase positive count.
        elif num < 0:
            n += 1             # Increase negative count.
        else:
            z += 1              # Increase zero count.

    return [p, n, z]           # Return all three counts in a list.

a = [-10, 20, 0, -40, 0, 50, -60]
print(count(a))                # [2, 3, 2]


# ============================================================
#5. LIST UNPACKING USING *
# ============================================================

a = [25, 10.8, 'Hyd', True]

x, *y = a                      # First element goes to x; remaining elements go to y.
print('x : ', x)               # x : 25
print('y : ', y)               # y : [10.8, 'Hyd', True]

*p, q = a                      # Last element goes to q; remaining elements go to p.
print('p : ', p)               # p : [25, 10.8, 'Hyd']
print('q : ', q)               # q : True


# ============================================================
#6. LIST UNPACKING WITH MULTIPLE VARIABLES
# ============================================================

a = [25, 10.8, 'Hyd', True]

# a, b, c, d, e = a
# ValueError: Too many values to unpack (expected 5).
# Four elements cannot be unpacked into five variables.

a, b, *c, d = [25, 10.8, 'Hyd', True]
print('a : ', a)               # a : 25
print('b : ', b)               # b : 10.8
print('c : ', c)               # c : []
print('d : ', d)               # d : True

# a, b, *c, d, e, f = [25, 10.8, 'Hyd', True]
# ValueError: Not enough values to unpack.
# At least four elements are required for a, b, d, e and f.


# ============================================================
#7. UNDERSCORE IN LIST UNPACKING
# ============================================================

a = [25, 10.8, 'Hyd', True]

a, b, _, d = a                 # _ also receives a value.
print('a : ', a)               # a : 25
print('b : ', b)               # b : 10.8
print('_ : ', _)               # _ : Hyd
print('d : ', d)               # d : True


# ============================================================
#8. REPEATED VARIABLE NAMES IN UNPACKING
# ============================================================

a = [25, 10.8, 'Hyd', True, 3+4j]

a, b, a, d, a = a              # Reassigning a multiple times.
print('a : ', a)               # a : (3+4j)
print('b : ', b)               # b : 10.8
print('d : ', d)               # d : True

# The last assignment to variable a overwrites earlier assignments.


# ============================================================
#9. TRICKY PROGRAM - REPEATED UNDERSCORE
# ============================================================

a = [25, 10.8, 'Hyd', True, 3+4j]

a, b, _, d, _ = a
print('a : ', a)               # a : 25
print('b : ', b)               # b : 10.8
print('_ : ', _)               # _ : (3+4j)
print('d : ', d)               # d : True
print('_ : ', _)               # _ : (3+4j)

# Both underscore variables refer to the same variable name.
# The second assignment overwrites the first one.


# ============================================================
#10. IDENTIFY ERROR - MULTIPLE STARRED VARIABLES
# ============================================================

a = [25, 10.8, 'Hyd', True, 3+4j]

# a, *b, c, *d, e = a
# SyntaxError: Multiple starred expressions in assignment.
# Only one starred target is allowed in an unpacking assignment.


# ============================================================
#11. UNPACKING A NESTED LIST
# ============================================================

a = [[25, 10.8], 'Hyd', True]

x, y, z = a
print('x : ', x)               # x : [25, 10.8]
print('y : ', y)               # y : Hyd
print('z : ', z)               # z : True


# ============================================================
#12. NESTED LIST UNPACKING
# ============================================================

a = [[25, 10.8], 'Hyd', True]

[x, y], c, d = a               # Inner list is also unpacked.
print('x : ', x)               # x : 25
print('y : ', y)               # y : 10.8
print('c : ', c)               # c : Hyd
print('d : ', d)               # d : True

# x, y, c, d = a
# ValueError: Only three outer elements are available,
# but four variables are provided.


# ============================================================
#13. COMPARING LISTS
# ============================================================

a = [10, 20, 15, 18]
b = [10, 20, 15, 18]
c = [10, 20, 25, 9]
d = [10, 20, 7, 22]

print(a == b)                  # True - Same elements and order.
print(a is b)                  # False - Different list objects.
print(a < c)                   # True - 15 is less than 25.
print(a > d)                   # True - 15 is greater than 7.
print(a >= c)                  # False
print(a <= d)                  # False
print(a != c)                  # True
print(a != b)                  # False
print(a == c)                  # False

# Lists are compared element by element from left to right.


# ============================================================
#14. COMPARING LISTS WITH DIFFERENT ORDER
# ============================================================

a = [10, 20, 15, 18]
b = [20, 18, 15, 10]

print(a == b)                  # False - Order is different.
print(a is b)                  # False - They are different objects.


# ============================================================
#15. len() FUNCTION
# ============================================================

a = [25, 10.8, 'Hyd', True]
print(len(a))                  # 4 - Four outer elements.

b = []
print(len(b))                  # 0 - Empty list.

c = [[10, 20], 30, 40]
print(len(c))                  # 3 - Inner list counts as one element.

# len(list) returns the number of elements in the list.


# ============================================================
#16. sum() FUNCTION
# ============================================================

a = [25, 10.8, True]
print(sum(a))                  # 36.8 - True is treated as 1.

b = [3+4j, 5+6j]
print(sum(b))                  # (8+10j)

# c = [25, 10.8, True, 3+4j, False]
# print(sum(c))                # TypeError: Cannot add complex and integer
                                #? Python actually supports complex addition.
c = [25, 10.8, True, 3+4j, False]
print(sum(c))                  # (36.8+4j)

d = [10, 20, 15, 18]
print(sum(d))                  # 63

# e = [25, 10.8, 'Hyd', True]
# print(sum(e))                # TypeError: Cannot add an integer and string.

# sum(list) returns the sum of numeric elements.


# ============================================================
#17. SUM OF INNER LIST ELEMENTS
# ============================================================

a = [[10, 20, 15, 18]]

print(sum(a[0]))               # 63 - Sum of inner list elements.
print(sum(a[0]))               # Another way: access inner list using index 0.

# sum(a) would raise TypeError because a contains a list,
# and sum() cannot add an integer to an inner list.


# ============================================================
#18. max() AND min() FUNCTIONS
# ============================================================

a = [10, 20, 15, 18, 30, 5, 12]

print(max(a))                  # 30 - Largest number.
print(min(a))                  # 5 - Smallest number.

b = ['Rama', 'Sita', 'Rajesh', 'Kiran', 'Amar', 'Vamsi', 'Manohar']

print(max(b))                  # Vamsi - Alphabetically greatest.
print(min(b))                  # Amar - Alphabetically smallest.

c = [25, 10.8, 3+4j, True]

# print(max(c))                # TypeError: Complex numbers cannot be ordered.
# print(max([25, '35']))       # TypeError: Integer and string cannot be compared.
# print(max([]))               # ValueError: Empty sequence.
# print(min([]))               # ValueError: Empty sequence.

# max(list) returns the largest element.
# min(list) returns the smallest element.


# ============================================================
#19. list() FUNCTION
# ============================================================

a = (10, 20, 15, 18)
b = list(a)                    # Converts tuple into list.

print(b)                       # [10, 20, 15, 18]
print(type(b))                 # <class 'list'>
print(a is b)                  # False - Different objects.
print(a == b)                  # False - Tuple and list are different types.


# ============================================================
#20. list() FUNCTION WITH DIFFERENT SEQUENCES
# ============================================================

a = range(4, 10, 2)
b = list(a)

print(b)                       # [4, 6, 8]
print(type(b))                 # <class 'list'>

a = list('Vamsi')
print(a)                       # ['V', 'a', 'm', 's', 'i']

a = list()
print(a)                       # [] - Creates empty list.

a = {25, 10.8, 'Hyd', True}
print(list(a))                 # Converts set into list.
                               # Order is not guaranteed.

# print(list(25))              # TypeError: Integer is not iterable.
# print(list(10.8))            # TypeError: Float is not iterable.
# print(list(True))            # TypeError: Boolean is not iterable.
# print(list(None))            # TypeError: None is not iterable.

# list(sequence) converts a sequence/iterable into a list.
# list() without arguments creates an empty list.


# ============================================================
#21. list() WITH NESTED SEQUENCES
# ============================================================

a = ((10, 20), (30, 40, 50), (60, 70, 80, 90))
print(list(a))                 # [(10, 20), (30, 40, 50), (60, 70, 80, 90)]

b = {(10, 20), (30, 40, 50), (60, 70, 80, 90)}
print(list(b))                 # Converts set into list.
                               # Order is not guaranteed.

c = ([10, 20], (30, 40), {50, 60})
print(list(c))                 # [[10, 20], (30, 40), {50, 60}]


# ============================================================
#22. sorted() FUNCTION
# ============================================================

a = [10, 20, 15, 5, 12]

b = sorted(a)
print(b)                       # [5, 10, 12, 15, 20]
print(type(b))                 # <class 'list'>

c = sorted(a, reverse=True)
print(c)                       # [20, 15, 12, 10, 5]
print(a)                       # [10, 20, 15, 5, 12]
                               # Original list remains unchanged.

# sorted() returns a new sorted list.
# reverse=True sorts in descending order.


# ============================================================
#23. SORTING STRINGS USING sorted()
# ============================================================

a = ['Rama', 'Rajesh', 'Amar', 'Sita', 'Vamsi', 'Kiran', 'Rama Rao']

b = sorted(a)
print(b)                       # ['Amar', 'Kiran', 'Rajesh', 'Rama', 'Rama Rao', 'Sita', 'Vamsi']

c = sorted(a, reverse=True)
print(c)                       # ['Vamsi', 'Sita', 'Rama Rao', 'Rama', 'Rajesh', 'Kiran', 'Amar']

print(a)                       # Original list remains unchanged.


# ============================================================
#24. sorted() WITH DIFFERENT DATA TYPES
# ============================================================

a = [25, 10.8, 'Hyd', True]

# print(sorted(a))
# TypeError: Integer, float, string and boolean cannot all be compared.

a = [25, 10.8, True]
print(sorted(a))               # [True, 10.8, 25]
                               # True is treated as 1.


# ============================================================
#25. all() FUNCTION
# ============================================================

a = [12 > 10, 5 < 20, 30 == 30]
print(all(a))                  # True - All conditions are True.

b = [9 >= 6, 12 <= 9, 6 == 6]
print(all(b))                  # False - One condition is False.

c = [25, 10.8, '', True, 3+4j, 'Hyd']
print(all(c))                  # False - Empty string is falsy.

d = [10, 0, 20]
print(all(d))                  # False - Zero is falsy.

e = []
print(all(e))                  # True - Empty iterable returns True.

# all() returns True only when every element is truthy.
# It returns False if at least one element is falsy.


# ============================================================
#26. any() FUNCTION
# ============================================================

a = [12 > 18, 5 < 20, 35 == 30]
print(any(a))                  # True - At least one condition is True.

b = [12 > 18, 25 < 20, 35 == 30]
print(any(b))                  # False - All conditions are False.

c = [0, 0.0, '', 25, 0+0j, False]
print(any(c))                  # True - 25 is truthy.

d = [0, 0.0, '', 0+0j, False]
print(any(d))                  # False - All elements are falsy.

e = []
print(any(e))                  # False - Empty iterable returns False.

# any() returns True if at least one element is truthy.
# It returns False when every element is falsy.


# ============================================================
#27. del OPERATOR
# ============================================================

a = [10, 20, 15, 18]

print(a)                       # [10, 20, 15, 18]

del a[2]                       # Deletes element at index 2.
print(a)                       # [10, 20, 18]

# del a[3]                     # IndexError: Index 3 does not exist.

del a                          # Deletes the entire variable.

# print(a)                     # NameError: Variable a no longer exists.


# ============================================================
#28. append() METHOD
# ============================================================

a = [10, 20, 15, 18]

print(a)                       # [10, 20, 15, 18]

a.append(19)                   # Adds 19 at the end of the list.
print(a)                       # [10, 20, 15, 18, 19]


# ============================================================
#29. APPENDING DIFFERENT DATA TYPES
# ============================================================

a = []

print(a)                       # []

a.append(25)                   # Adds integer.
a.append(10.8)                 # Adds float.
a.append('Hyd')                # Adds string.
a.append(True)                 # Adds boolean.

print(a)                       # [25, 10.8, 'Hyd', True]


# ============================================================
#30. APPENDING ELEMENTS USING FOR LOOP
# ============================================================

a = []

for x in range(0, 50, 10):
    a.append(x)                # Adds each generated value to the list.

print(a)                       # [0, 10, 20, 30, 40]


# ============================================================
#31. ACCESSING ELEMENTS OF A NESTED LIST
# ============================================================

a = [10, 20, 30]

a.append('Hyd')
print(a)                       # [10, 20, 30, 'Hyd']

print(len(a))                  # 4

print(a[3])                    # Hyd - Fourth element.
print(a[3][0])                 # H - First character.
print(a[3][1])                 # y - Second character.
print(a[3][2])                 # d - Third character.


# ============================================================
#32. COUNT NUMBER OF CURRENCY NOTES
# ============================================================

def denom(n):
    b = []                     # Empty list to store note counts.

    for x in [500, 200, 100, 50, 20, 10, 5, 2, 1]:
        b.append(n // x)       # Number of notes of current denomination.
        n = n % x              # Remaining amount after using those notes.

    return b                   # Return all note counts.

n = int(input("Enter the number: "))   # Example: 2628

result = denom(n)
a = [500, 200, 100, 50, 20, 10, 5, 2, 1]

for i in range(len(a)):
    if result[i] > 0:
        print(a[i], "-", result[i])

# Output:
# 500 - 5
# 100 - 1
# 20 - 1
# 5 - 1
# 2 - 1
# 1 - 1

# // gives quotient (number of notes).
# % gives remainder (remaining amount).


# ============================================================
#33. MERGE TWO SORTED LISTS WITHOUT sorted() OR sort()
# ============================================================

def merge(a, b):
    c = []                     # Empty list for merged elements.
    i = 0                      # Index of first list.
    j = 0                      # Index of second list.

    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            c.append(a[i])     # Add smaller element from first list.
            i += 1
        else:
            c.append(b[j])     # Add smaller element from second list.
            j += 1

    c.extend(a[i:])             # Add remaining elements of first list.
    c.extend(b[j:])             # Add remaining elements of second list.

    return c

a = [10, 20, 30, 40, 50]
b = [5, 12, 20, 37]

print(merge(a, b))              # [5, 10, 12, 20, 20, 30, 37, 40, 50]


# ============================================================
#34. insert() METHOD
# ============================================================

a = [10, 20, 30, 40]
b = [50, 60, 70]

a.insert(2, b)                 # Inserts the entire list b at index 2.

print(a)                       # [10, 20, [50, 60, 70], 30, 40]
print(len(a))                  # 5 - Inner list counts as one element.

print(a[2])                    # [50, 60, 70]
print(a[2][0])                 # 50
print(a[2][1])                 # 60
print(a[2][2])                 # 70


# ============================================================
#35. remove() METHOD
# ============================================================

try:
    a = [10, 20, 15, 18, 15, 12, 15, 19]

    a.remove(15)               # Removes only the first occurrence of 15.
    print(a)                   # [10, 20, 18, 15, 12, 15, 19]

    a.remove(25)               # 25 is not present in the list.

except ValueError:
    print('25 is not in the list')

# remove(x) deletes the first occurrence of x.
# If x is absent, it raises ValueError.


# ============================================================
#36. DELETE ALL OCCURRENCES OF AN ELEMENT
# ============================================================

def del_element(a, x):
    while x in a:              # Repeat while x is present.
        a.remove(x)            # Remove one occurrence each time.
    return a

a = [10, 20, 15, 18, 19, 15, 17, 20, 15, 14]
x = 15

print(del_element(a, x))       # [10, 20, 18, 19, 17, 20, 14]

# A while loop is used to remove every occurrence.
# Removing elements directly inside a for loop can skip elements.


# ============================================================
#37. SORT A LIST WITHOUT sorted() OR sort()
# ============================================================

def sort(a):
    b = []                     # Empty list for sorted elements.

    while a != []:             # Repeat until input list becomes empty.
        mini = min(a)          # Find smallest element.
        b.append(mini)         # Add smallest element to new list.
        a.remove(mini)         # Remove it from original list.

    return b

a = [10, 20, 15, 18, 5]

print(sort(a))                 # [5, 10, 15, 18, 20]

# Each iteration selects the smallest element and transfers it to b.


# ============================================================
#38. FIND N-TH LARGEST DISTINCT ELEMENT
# ============================================================

def nth_largest(a, n):
    b = list(set(a))           # Remove duplicate elements.
    b.sort(reverse=True)       # Arrange in descending order.

    if n <= 0 or n > len(b):
        return 'Element does not exist'

    return b[n-1]              # Index starts from zero.

a = [10, 20, 30, 25, 40, 35, 12, 5]

print(nth_largest(a, 3))       # 30 - Third largest distinct element.
print(nth_largest(a, 10))      # Element does not exist.


# ============================================================
#39. pop() METHOD
# ============================================================

a = [10, 20, 15, 18, 12]

print(a.pop(2))                # 15 - Removes and returns index 2.
print(a)                       # [10, 20, 18, 12]

# print(a.pop(len(a)))         # IndexError: Index 4 is out of range.

print(a.pop(-3))               # 20 - Removes element at negative index -3.
print(a)                       # [10, 18, 12]

# print(a.pop(-4))             # IndexError: Invalid negative index.

print(a.pop())                 # 12 - Removes last element.
print(a)                       # [10, 18]

b = []

# b.pop()                      # IndexError: Cannot pop from empty list.

# pop(index) removes and returns the element at the given index.
# pop() without arguments removes and returns the last element.


# ============================================================
#40. clear() METHOD
# ============================================================

a = [10, 20, 15, 18]

print(a)                       # [10, 20, 15, 18]

a.clear()                      # Removes all elements from the list.

print(a)                       # [] - List becomes empty.

# clear() removes all elements but the list variable still exists.


# ============================================================
#41. reverse() METHOD
# ============================================================

a = [10, 20, 15, 18]

print(a)                       # [10, 20, 15, 18]

a.reverse()                    # Reverses elements in the same list.

print(a)                       # [18, 15, 20, 10]

# reverse() modifies the original list.


# ============================================================
#42. sort() METHOD
# ============================================================

a = [10, 20, 15, 18, 5]

print(a)                       # [10, 20, 15, 18, 5]

a.sort()                       # Sorts original list in ascending order.
print(a)                       # [5, 10, 15, 18, 20]

a.sort(reverse=True)           # Sorts original list in descending order.
print(a)                       # [20, 18, 15, 10, 5]

# sort() modifies the original list and returns None.


# ============================================================
#43. SORTING STRINGS USING sort()
# ============================================================

a = ['Rama', 'Rajesh', 'Amar', 'Sita', 'Vamsi', 'Kiran', 'Rama Rao']

print(a)                       # Original list.

a.sort()
print(a)                       # ['Amar', 'Kiran', 'Rajesh', 'Rama', 'Rama Rao', 'Sita', 'Vamsi']

a.sort(reverse=True)
print(a)                       # ['Vamsi', 'Sita', 'Rama Rao', 'Rama', 'Rajesh', 'Kiran', 'Amar']


# ============================================================
#44. IDENTIFY ERROR IN sort()
# ============================================================

a = [25, 10.8, 'Hyd', True]

# a.sort()
# TypeError: '<' not supported between instances of str and int.
# Different incompatible data types cannot be sorted together.


# ============================================================
#45. count() METHOD
# ============================================================

a = [10, 20, 15, 18, 15, 12, 14, 15, 19]

print(a.count(15))             # 3 - 15 occurs three times.
print(a.count(25))             # 0 - 25 is absent.
print(len(a))                  # 9 - Total number of elements.

# count(x) returns the number of occurrences of x.


# ============================================================
#46. REMOVE ALL DUPLICATE ELEMENTS
# (NOT EVEN SINGLE OCCURRENCE)
# ============================================================

def remove_dup_element(a):
    b = []                     # Store elements occurring exactly once.

    for x in a:
        if a.count(x) == 1:    # Check whether x occurs only once.
            b.append(x)        # Add unique element to new list.

    return b

a = [17, 10, 20, 10, 15, 19, 10, 14, 12, 10, 18, 15, 19, 12, 19]

print(remove_dup_element(a))   # [17, 20, 14, 18]

# Elements occurring more than once are completely removed.


# ============================================================
#47. CHECK WHETHER ALL ELEMENTS ARE IDENTICAL
# ============================================================

def identical(a):
    if len(a) == 0:
        return 'List is empty'

    if a.count(a[0]) == len(a):
        return 'All the elements are identical'
    else:
        return 'All the elements are not identical'

a = [25, 25, 25, 25]
print(identical(a))            # All the elements are identical

a = [10, 10, 20, 10]
print(identical(a))            # All the elements are not identical

# Compare the number of occurrences of the first element
# with the total number of elements.


# ============================================================
#48. FIND INDEXES OF ALL LARGEST ELEMENTS
# ============================================================

def duplar(a):
    b = []                     # Stores indexes of largest elements.
    largest = max(a)           # Find the largest value.

    for i in range(len(a)):
        if a[i] == largest:    # Check whether current element is largest.
            b.append(i)        # Store its index.

    print('Number of times largest element is repeated:', len(b))
    return b

a = [10, 20, 30, 25, 18, 30, 19, 18, 30, 25]

print(duplar(a))               # [2, 5, 8]
# Number of times largest element is repeated: 3

# max() finds the largest value.
# The for loop finds every index containing that value.


# ============================================================
#49. COUNT CHARACTERS, WORDS, SPACES, TABS, SENTENCES,
#     VOWELS AND CONSONANTS
# ============================================================

def count_all(s):
    chars = len(s)              # Total characters including spaces.
    words = len(s.split())      # Total words.
    spaces = s.count(' ')       # Number of ordinary spaces.
    tabs = s.count('\t')        # Number of tab characters.
    sentences = s.count('.') + s.count('?') + s.count('!')

    vowels = 0
    consonants = 0

    for ch in s:
        if ch.isalpha():        # Consider alphabetic characters only.
            if ch.lower() in 'aeiou':
                vowels += 1
            else:
                consonants += 1

    return [chars, words, spaces, tabs, sentences, vowels, consonants]

b = ['Chars', 'Words', 'Spaces', 'Tabs',
     'Sentences', 'Vowels', 'Consonants']

s = input('Enter a string: ')   # Example: Rama Rao

a = count_all(s)

print(b)
print(a)

# Output for "Rama Rao":
# ['Chars', 'Words', 'Spaces', 'Tabs', 'Sentences', 'Vowels', 'Consonants']
# [8, 2, 1, 0, 0, 4, 3]


# ============================================================
#50. index() METHOD
# ============================================================

a = [10, 20, 15, 12, 14, 15, 18, 19, 15, 12, 25]

try:
    i = a.index(15)             # Finds first occurrence of 15.

    while True:
        print(i)                # Prints current index.
        i = a.index(15, i+1)    # Searches from next index.

except ValueError:
    print(f'15 is found {a.count(15)} times')

# Output:
# 2
# 5
# 8
# 15 is found 3 times

# index(x) returns the index of the first occurrence.
# index(x, start) searches from the specified starting index.
# If the element is absent, ValueError is raised.


# ============================================================
#51. copy() METHOD
# ============================================================

a = [10, 20, 15, 18]

b = a.copy()                   # Creates a new list with same elements.
print(b)                       # [10, 20, 15, 18]
print(a is b)                  # False - Different objects.
print(a == b)                  # True - Same elements.

c = a[:]                       # Another way to create a shallow copy.
print(c)                       # [10, 20, 15, 18]
print(a is c)                  # False
print(a == c)                  # True

d = a                          # Assigns the same list reference.
print(d)                       # [10, 20, 15, 18]
print(a is d)                  # True - Same object.
print(a == d)                  # True - Same elements.

# copy() and slicing create a new list.
# Direct assignment creates another reference to the same list.


# ============================================================
#52. LIST ALIASING
# ============================================================

a = [10, 20, 15, 18]

b = a                          # Both variables refer to the same list.

print(a is b)                  # True - Same object.
print(a == b)                  # True - Same elements.

b[2] = 12                      # Changes the third element through b.

print(a)                       # [10, 20, 12, 18]
                               # a also changes because both refer
                               # to the same list.

print(b)                       # [10, 20, 12, 18]