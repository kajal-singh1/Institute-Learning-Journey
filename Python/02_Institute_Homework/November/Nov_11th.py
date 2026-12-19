#1 Find outputs - Import keyword module

import keyword

print(keyword.kwlist)        # List of Python keywords
print(keyword)               # Module information
print(len(keyword.kwlist))   # Number of keywords
print(type(keyword.kwlist))  # <class 'list'>
print(keyword.kwlist)


#2 Find outputs - Import using from keyword import *

from keyword import *

print(kwlist)
print(len(kwlist))
print(type(kwlist))
print(kwlist)


#3 How to read float input?

x = float(input('Enter float number: '))
print(type(x))
print(x)

# Input       Result
# 10.8        10.8
# 25          25.0
# 3+4j        ValueError
# True        ValueError


#4 Identify the issue - Boolean input

x = bool(input('Enter Boolean input: '))
print(type(x))
print(x)

# Input       Result
# True        True
# False       True
# Empty       False
# 25          True
# 10.8        True
# Hyd         True
# Space       True


#5 How to read complex input?

x = complex(input('Enter complex number: '))
print(type(x))
print(x)

# Input       Result
# 3+4j        (3+4j)
# 4j          4j
# j           ValueError
# 25          (25+0j)
# 10.8        (10.8+0j)
# True        ValueError
# Ten         ValueError
# 3+j4        ValueError


#6 Tricky program - eval()

print(eval("    'hyd'   "))

hyd = 'Sec'
print(eval('hyd'))

sec = '25'
print(eval('sec'))
print(eval(sec))

cyb = 10.8
print(eval('cyb'))

# print(eval(cyb))  # TypeError: eval() expects a string or code object


#7 Tricky program - eval() with print()
print(eval('print("Hyd")'))


#8 Find outputs - bool() and eval()

print(bool('False'))    # True
print(eval('False'))    # False
print(bool(''))         # False
print(eval('  ""  '))   # Empty string
# print(eval(''))       # SyntaxError
print(eval('  " "   ')) # String containing one space
# print(eval(' '))      # SyntaxError


#9 Advantage of eval(input())

x = eval(input('Enter any input: '))
print(type(x))
print(x)

# Input                 Result
# 25                    int
# 10.8                  float
# 3+4j                  complex
# False                 bool
# None                  NoneType
# Hyd                   NameError
# 'Hyd'                 str
# [25, 10.8, 'Hyd']     list


#10 Better approach to read string input

a = input('Enter any string: ')
print(len(a))
print(a)

# eval() is not required for ordinary string input.
# b = eval(input('Enter any string: '))


#11 Find outputs - print() with end and sep

a, b, c = 25, 10.8, 'Hyd'

print(a, b, c, end='---')
print(a, b, c, sep=',,,')
print(a, b, c, sep=':::', end='\t\t\t')
print(a, b, c)


#12 Find outputs - Empty print()

print('Hyd')
print()
print('Sec')
print()
print('Cyb')


#13 Find outputs - Printing different collections

l = [10, 20, 30, 40]
t = (10, 20, 30, 40)
s = {10, 20, 30, 40}

print(l, t, s)


#14 Find outputs - Basic % formatting

a = 25
b = '%f' % a
print(b)
print(type(b))

x = 10.8
y = '%i' % x
print(y)
print(type(y))

m = [10, 20, 15, 18]
n = '%s' % m
print(n)
print(type(n))


#15 Find outputs - Float formatting

a = 10.9274

print('%8.2f' % a)
print('%9.1f' % a)
print('%10.3f' % a)
print('%.2f' % a)
print('%.6f' % a)
print('%f' % a)
print('%g' % a)


#16 Find outputs - String formatting

a = 'Hyd'

print('%7s' % a)
print('%-7s' % a)
print('%2s' % a)
print('%s' % a)

print('%s', a)   # Prints %s Hyd

# print('%s' a)       # SyntaxError
# print('%s', %a)     # SyntaxError


#17 Find outputs - List formatting
a = [10, 20, 30, 40]

print('%s' % a)
print('%s', a)    # Prints %s and the list
# print('%s' a)   # SyntaxError
# print('%s', %a) # SyntaxError
# print('%l' % a) # ValueError: unsupported format character

print(a)


#18 Find outputs - Multiple values using % formatting

a = 25
b = 10.9274
c = 'Hyd'

print('%d    %f    %s' % (a, b, c))
print('%i    %g    %s' % (a, b, c))
print('%s    %s    %s' % (a, b, c))

# print('%d    %g    %s', a, b, c)  # Does not perform formatting
# print('%d    %g    %s' a, b, c)   # SyntaxError
# print('%d    %g    %s', %(a,b,c)) # SyntaxError
# print('%d    %g    %s' % a % b % c) # TypeError

print('%d' % a, '%f' % b, '%s' % c)


#19 Find outputs - Basic f-string formatting

x = 25
y = f'{x}'
print(y)
print(type(y))

x = 10.8
y = f'{x}'
print(y)
print(type(y))

x = [10, 20, 30, 40]
y = f'{x}'
print(y)
print(type(y))


#20 Find outputs - F-string with multiple variables

a, b, c = 25, 10.8, 'Hyd'

print(f'{a} \t {b} \t {c}')
print(f'a = {a} \t b = {b} \t c = {c}')
print(f'{a=} \t {b=} \t {c=}')
print(f'{a:} \t {b:} \t {c:}')

print('a = {a} \t b = {b} \t c = {c}')

print(f'a = a \t b = b \t c = c')

# x and y are not defined in this program section.
# print(f'{x =} \t {y =} \t {z =}')  # NameError if z is undefined


#21 Find outputs - Integer formatting using f-string

x = 9247

print(x)
print(f'{x}')
print(f'{x:7}')
print(f'{x:07}')


#22 Find outputs - Float formatting using f-string

x = 123.9274

print(x)
print(f'{x:8.2f}')
print(f'{x:9.1f}')
print(f'{x:10.3f}')
print(f'{x:.2f}')
print(f'{x:.6f}')
print(f'{x}')


#23 Find outputs - Curly braces in f-strings

x = 25

print(f'{x}')
print(f'{{x}}')
print(f'{{{x}}}')
print(f'{{{{x}}}}')
print(f'{{{{{x}}}}}')
print(f'{{{{{{x}}}}}}')
print(f'{{{{{{{x}}}}}}}')
print(f'{{{{{{{{x}}}}}}}}')

#24
a = [10, 20, 30, 40]

print('%s' % a)
print('%s', a)    # Prints %s and the list