#1. Relational operators demonstration
print(9 >= 5)              # True
print(9 >= 9)              # True
print(9 >= 12)             # False
print(6 <= 8)              # True
print(6 <= 6)              # True
print(6 <= 4)              # False
print(9 != 7)              # True
print(6 == 8)              # False
print(True > False)        # True (True = 1, False = 0)
print(3 + 4j == 3 + 4j)   # True
print(3 + 4j == 5 + 6j)   # False
print(3 + 4j != 5 + 6j)   # True
print(10 == 10.0)          # True
# print(3 + 4j > 3 + 4j)
# TypeError: Complex numbers cannot be compared using >, <, >= or <=.
# Note:
# Complex numbers support == and != comparisons only.


#2. String relational operators
print('Rama' > 'Rajesh')       # True ('m' > 'j')
print('Rama' < 'Sita')         # True ('R' < 'S')
print('Hyd' == 'Hyd')          # True
print('Rama' <= 'Ramana')      # True
print('Rama Rao' >= 'Rama')    # True
print('Hyd' != 'Sec')          # True
print('HYD' < 'hyd')           # True
# Note:
# Strings are compared character by character using Unicode values.
# Comparison is case-sensitive.


#3. Chaining relational operators
print(10 < 20 < 30)        # True
print(10 >= 20 < 30)       # False
print(10 < 20 > 30)        # False
print(1 < 2 < 3 < 4)       # True
print(1 < 2 > 3 > 1)       # False
print(4 > 3 >= 3 > 2)      # True
# Note:
# 10 < 20 < 30 means 10 < 20 and 20 < 30.


#4. and operator demonstration
print(True and False)       # False
print(False and True)       # False
print(False and False)      # False
print(True and True)        # True
print(10 and 20)            # 20
print(0 and 20)             # 0
print(-25 and 0)             # 0
print('' and 25)             # ''
print(6j and 'Hyd')          # Hyd
print(0j and 'Sec')          # 0j
print('Hyd' and 10.8)        # 10.8
print(10 and 20 and 30)      # 30
# Note:
# and returns the first falsy operand.
# If all operands are truthy, it returns the last operand.


#5. not operator demonstration
print(not True)          # False
print(not False)         # True
print(not 25)            # False
print(not 0)             # True
print(not 'Hyd')         # False
print(not '')            # True
print(not -10)           # False
print(not not 'Hyd')     # True
# Notes:
# not is a unary operator.
# and and or are binary operators.
# not returns only True or False.
# Unary operators associate from right to left.
# ** associates from right to left.


#6. Tricky program - Find outputs
i = 10
i = not i > 14
print(i)    # True
print(not (6 < 4 or 9 >= 5 and 6 != 6))   # False
# Explanation:
# 6 < 4  = False
# 9 >= 5 = True
# 6 != 6 = False
# False or True and False = False
# not False = True
# Correction: The final output is True.


#7. Assignment operators demonstration
a = 25
print(a)        # 25
b = a
print(b)        # 25
print(a is b)   # True
x = 4
y = 5
z = x + y * 6
print(z)        # 34
# 25 = a
# SyntaxError: Cannot assign a value to a literal.
# a + b = x + y
# SyntaxError: Cannot assign a value to an expression.
# Note:
# Assignment is performed from right to left.


#8. Find outputs - Multiple assignment
a = b = c = 25
print(id(a))    # Same ID for all three variables
print(id(b))    # Same ID
print(id(c))    # Same ID
print(a, b, c)  # 25 25 25
# Note:
# All three variables refer to the same integer object.
# Exact ID values vary between executions.


#9. Find outputs - Multiplication assignment
a, b, c = 3, 4, 5
print(a, id(a))     # 3 and its ID
a *= b + c
print(a, id(a))     # 27 and its ID
# Explanation:
# a *= b + c
# a = a * (b + c)
# a = 3 * (4 + 5)
# a = 27
# Integer objects are immutable, so a now refers to another object.


#10. Find outputs - Modulus assignment
a = 20
print(a, id(a))     # 20 and its ID
a %= 3 + 2 * 4
print(a, id(a))     # 2 and its ID
# Explanation:
# a %= 3 + 2 * 4
# a = 20 % 11
# a = 9
# Correction: 20 % 11 = 9, so the output is 9.


#11. Find outputs - Exponent assignment
a = 3
print(a, id(a))     # 3 and its ID
a **= 4
print(a, id(a))     # 81 and its ID
# Explanation:
# a = 3 ** 4 = 81


#12. Tricky program - List += operator
a = [10, 20, 30]
b = [40, 50, 60]
print(a, id(a))     # [10, 20, 30] and ID
a += b
print(a, id(a))     # [10, 20, 30, 40, 50, 60] and same ID
# Note:
# += modifies the existing list in place.


#13. Tricky program - List + operator
a = [10, 20, 30]
b = [40, 50, 60]
print(a, id(a))     # [10, 20, 30] and ID
a = a + b
print(a, id(a))     # [10, 20, 30, 40, 50, 60] and a new ID
# Note:
# + creates a new list.
# The variable a refers to the new list.


#14. Tricky program - Tuple += operator
a = (10, 20, 30)
b = (40, 50, 60)
print(a, id(a))     # Original tuple and ID
a += b
print(a, id(a))     # Combined tuple and a new ID
# Output value:
# (10, 20, 30, 40, 50, 60)
# Note:
# Tuples are immutable.
# += creates a new tuple and assigns it to a.


#15. Tricky program - Tuple + operator
a = (10, 20, 30)
b = (40, 50, 60)
print(a, id(a))     # Original tuple and ID
a = a + b
print(a, id(a))     # Combined tuple and a new ID
# Output value:
# (10, 20, 30, 40, 50, 60)


#16. Identity operators demonstration
a = 25
b = 25
print(a is b)       # True
print(a is not b)   # False
print(a == b)       # True
# Note:
# is checks object identity.
# == checks value equality.


#17. Find outputs - Integer and float identity
a = 25
b = 25.0
print(a is b)       # False
print(a is not b)   # True
print(a == b)       # True
# Note:
# Values are equal, but they are different objects with different types.


#18. Find outputs - List, tuple, set and range equality
x = [1, 2, 3, 4]
y = [1, 2, 4, 3]
print(x == y)       # False (List order matters)
a = (4, 1, 3, 2)
b = (4, 2, 3, 1)
print(a == b)       # False (Tuple order matters)
p = {1, 2, 3, 4}
q = {4, 1, 3, 2}
print(p == q)       # True (Set order does not matter)
m = range(5)
n = range(5)
print(m == n)       # True
# Note:
# Lists and tuples are ordered.
# Sets are unordered collections.
# Ranges with the same sequence of values are equal.


#19. Find outputs - List and tuple comparison
a = [10, 20, 30]
b = (10, 20, 30)
print(a is b)       # False
print(a == b)       # False
# Note:
# List and tuple are different types.
# Their values may look the same, but they are not equal.


#20. Membership operators demonstration
list1 = [10, 20, 15, 12, 18]
print(15 in list1)       # True
print(19 in list1)       # False
print(14 not in list1)   # True
print(15 not in list1)   # False
# Note:
# in checks whether an element or substring exists.
# not in checks whether it does not exist.
# Empty string is present in every string.


#21. ++ and -- operators demonstration
a = 25
print(++a)       # 25
# Explanation: +(+a) = +25 = 25
# print(a++)     # SyntaxError
# Python does not support postfix increment.
print(a++1)      # 26
# Explanation: a + (+1) = 25 + 1
print(--a)       # 25
# Explanation: -(-a) = 25
# print(a--)     # SyntaxError
# Python does not support postfix decrement.
print(a--1)      # 26
# Explanation: a - (-1) = 25 + 1
print(-a)        # -25
print(+-a)       # -25
print(-+a)       # -25
# Note:
# Python does not have ++ or -- increment/decrement operators.
# Use a += 1 or a -= 1 instead.


#22. Semicolon demonstration
print('One');
print('Two');
print('Three');
print('Hyd'); print('Sec'); print('Cyb')
# Output:
# One
# Two
# Three
# Hyd
# Sec
# Cyb
# Note:
# Semicolon separates multiple statements on the same line.


#23. math.pow() function demonstration
import math
print(math.pow(2, 3))              # 8.0
print(math.pow(-2, -3))            # -0.125
print(math.pow(10, -2))            # 0.01
print(math.pow(4, math.pow(3, 2))) # 262144.0
# Note:
# math.pow() always returns a float.
# math.pow(3, 2) = 9.0
# math.pow(4, 9.0) = 262144.0


#24. math.fabs() function demonstration
import math
print(math.fabs(-10))       # 10.0
print(math.fabs(-25.6))     # 25.6
print(math.fabs(20))        # 20.0
print(math.fabs(35.8))      # 35.8
# print(fabs(-25))
# NameError: fabs is not defined.
# Use math.fabs(-25) or import fabs directly.
# Notes:
# fabs() returns the absolute value.
# It always returns a float.
# fabs() is defined in the math module.


#25. math.floor() and math.ceil() functions demonstration
import math
print(math.floor(10.8))     # 10
print(math.ceil(10.8))      # 11
print(math.floor(25.0))     # 25
print(math.ceil(25.0))      # 25
print(math.floor(-3.5))     # -4
print(math.ceil(-3.5))      # -3
print(math.floor(-9.0))     # -9
print(math.ceil(-9.0))      # -9
print(math.floor(25.1))     # 25
print(math.ceil(25.1))      # 26
# print(floor(3.5))
# NameError: floor is not defined.
# print(ceil(3.5))
# NameError: ceil is not defined.
# Notes:
# floor() returns the greatest integer less than or equal to x.
# ceil() returns the smallest integer greater than or equal to x.
# Both functions are defined in the math module.


#26. math.exp() function demonstration
import math
print(math.exp(1))       # 2.718281828459045
print(math.exp(2))       # 7.38905609893065
print(math.exp(0))       # 1.0
print(math.exp(-2))      # 0.1353352832366127
# Note:
# exp(x) calculates e raised to the power x.
# e is approximately 2.71828.
# math.exp(x) is equivalent to e ** x.

#27. or operator demonstration
print(True or False)       # True
print(False or True)       # True
print(True or True)        # True
print(False or False)      # False
print(10 or 20)            # 10
print(0 or 20)             # 20
print(-25 or 0)             # -25
print('' or 35)             # 35
print(6j or 'Hyd')          # 6j
print(0.0 or 3 + 4j)        # (3+4j)
print('Hyd' or 10.8)        # Hyd
# Notes:
# 1. or returns True when at least one operand is truthy.
# 2. or returns False when both operands are falsy.
# 3. If the first operand is truthy, it returns the first operand.
# 4. If the first operand is falsy, it returns the second operand.
# 5. Unlike and, or returns the first truthy operand.


#28. Multiple assignment (Home work)
x, y, z = 25, 10.8, 'Hyd'
print(x)       # 25
print(y)       # 10.8
print(z)       # Hyd
# Note:
# Multiple variables can be assigned values in a single statement.
# Values are assigned from left to right.


#29. Find outputs - Identity and equality operators
a = 'Hyd'
b = 'Hyd'
print(a is b)       # Usually True for these identical string literals
print(a is not b)   # Usually False
print(a == b)       # True
print()
x = [1, 2, 3, 4]
y = [1, 2, 3, 4]
print(x is y)       # False
print(x is not y)   # True
print(x == y)       # True
print()
m = (1, 2, 3, 4)
n = (1, 2, 3, 4)
print(m is n)       # Often True in CPython due to constant optimization
print(m is not n)   # Often False
print(m == n)       # True
# Notes:
# is checks whether two variables refer to the same object.
# == checks whether two objects have equal values.
# Do not use is to compare strings, lists or tuples by value.
# Identity results for immutable literals can depend on implementation
# and compiler optimizations.


#30. math.sqrt() function demonstration
import math
print(math.sqrt(25))                  # 5.0
print(math.sqrt(10))                  # 3.1622776601683795
print(math.sqrt(6.25))                # 2.5
print(math.sqrt(True))                # 1.0
# print(math.sqrt(3 + 4j))
# TypeError: Complex numbers are not supported by math.sqrt().
print(math.sqrt(math.sqrt(256)))      # 4.0
print(math.sqrt(math.pow(3, 4)))      # 9.0
# print(math.sqrt(-16))
# ValueError: math domain error.
# print(sqrt(49))
# NameError: sqrt is not defined.
# Use math.sqrt(49) or import sqrt from math.
# Notes:
# 1. sqrt(x) returns the square root of x.
# 2. math.sqrt(9) returns 3.0, not 3.
# 3. sqrt() always returns a float for valid inputs.
# 4. sqrt() is defined in the math module.
# 5. math.sqrt(x) searches for sqrt() inside the math module.
# 6. sqrt(x) searches for sqrt() in the current program's namespace.
# 7. math.sqrt() does not accept negative real numbers.
# 8. Inner functions execute before outer functions.
#
# Example:
# math.sqrt(math.pow(3, 4))
# First: math.pow(3, 4) = 81.0
# Next: math.sqrt(81.0) = 9.0

#31
s = 'Hyd is green city'
print('is' in s)         # True
print('was' in s)        # False
print('g' in s)          # True
print('z' in s)          # False
print(' ' in s)          # True
print('gre' in s)        # True
print('yd i' in s)       # True
print('' in s)           # True
print('' not in s)       # False