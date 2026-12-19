#1 Find outputs - F-string with curly braces

x = 25

print(f'{x}')             # 25
print(f'{{x}}')           # {x}
print(f'{{{x}}}')         # {25}
print(f'{{{{x}}}}')       # {{x}}
print(f'{{{{{x}}}}}')     # {{25}}
print(f'{{{{{{x}}}}}}')   # {{{x}}}
print(f'{{{{{{{x}}}}}}}') # {{{25}}}
print(f'{{{{{{{{x}}}}}}}}') # {{{{x}}}}


#2 Find outputs - Single quotes and double quotes in strings

a = 'Hyd is green city'
print(a)  # Hyd is green city

b = 'Hyd is "green" city'
print(b)  # Hyd is "green" city

c = 'Hyd is \'green\' city'
print(c)  # Hyd is 'green' city

# Correct way to use single quotes inside a string:
print("Hyd is 'green' city")  # Hyd is 'green' city

# The following statement causes a SyntaxError:
# print('Hyd is ' green ' city')


#3 Program to determine area and circumference of a circle

# Input: Radius of the circle
# Outputs: Area and circumference
# Formula for area: 3.14159 * radius * radius
# Formula for circumference: 2 * 3.14159 * radius

r = float(input('Enter radius of circle: '))

area = 3.14159 * r * r
circumference = 2 * 3.14159 * r

print('Radius:', r)
print('Area:', area)
print('Circumference:', circumference)