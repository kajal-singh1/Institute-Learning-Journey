#1
'''
Write  a  program  to  print  distinct  vowels  of  the  string  by  using  set

1) Let  input  be  RamA  Rao
    What  is  the  output  ?  --->  AO  (case  is  ignored)

2) Both  input  and  output  are  strings
'''
# def  vowels(str):
# 	How  to  return  distinct  vowels  of  the  string  by  using  set
# # End  of  the  function	
# How  to  read  a  string
# How  to  call  vowels()  function
# How  to  print  the  result
# def vowels(str):
#     str = set(str.upper())
#     return ''.join([i for i in str if i in 'AEIOU'])
# str = input("Enter the string: ")
# print(vowels(str))


#2
#  How  to  access  values  of  dictionary (Home  work)
# a  =  {'Empno'  :  25 ,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(How  to  print  value  25  in  dict  'a')
# print(How  to  print  'Rama Rao'  in  dict  'a')
# print(How  to  print  value  1000.65   in  dict  'a')
# print(a['Empno'])
# print(a['Ename'])
# print(a['Sal'])
# print(a.get('Empno'))


#3
# How  to  modify  values  of  dictionary  (Home  work)
# a  =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(a)
# print(id(a))
# # How  to  modify  1000.65  to  2000
# a["Sal"] = 2000
# # How  to  modify  'Rama  Rao'  to  'Sita'
# a["Ename"] = 'SIta'
# # How  to  modify  25   to  35
# a['Empno'] = 35
# print(a)
# print(id(a))

#4
#  How  to  append  key : value  pairs  to dictionary  (Home  work)
# a  =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(a)
# # How  to  append  'Gender' : 'M'  to  dictionary  'a'
# a['Gender'] = 'M'
# # How  to  append  'Married' :  True  to  dictionary  'a'
# a['Married'] = True
# print(a)

#5
# Find  outputs (Home  work)
# a = { }
# # How  to  append  10 : 'Rama'  to  dictionary  'a'
# a[10] = 'Rama'
# # How  to  append  20 : 'Sita'  to  dictionary  'a'
# a[20] = 'Sita'
# # How  to  append  15 : 'Rajesh'  to  dictionary  'a'
# a[30] = 'Rajesh'
# # How  to  append  18 : 'Kiran'  to  dictionary  'a'
# a[18] = 'Kiran'
# print(a)

#6
# How  to  remove  key : value  pairs  of  dictionary  (Home  work)
# a =  {'Empno'  :  25,  'Ename'  :  'Rama  Rao'  ,  'Sal'  :  1000.65  }
# print(a)
# # How  to  remove  'Sal' : 1000.65  from  dictionary  'a'
# del a['Sal']
# print(a)


#7
#  in  and  not  in  operators  (Home  work)
# a =  {10 : 20 , 30 : 40 , 50 : 60 , 70 : 80}
# print(30  in  a . keys())
# print(60  in  a . keys())
# print(60  in  a . values())
# print(30  in  a . values())
# print(50  in  a)
# print(20  in  a)
# print(70  not  in  a . keys())
# print(40  not  in  a . values())
# print(25  not  in  a)


#8
# What  are  the  outputs  if  input  is  {10: 'A', 20: 'B', 15: 'C' , 20 : 'D'}
# a = input('Enter  dictionary  :  ')
# print(a) # {10: 'A', 20: 'B', 15: 'C' , 20 : 'D'}
# print(type(a)) # str
# b = eval(a) 
# print(b) # {10: 'A', 20: 'D', 15: 'C'}
# print(type(b)) # dict


#9
#  *   and  **  operators  demo  program
# a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
# b = {*a}
# print(b) # {10, 18, 20, 15}
# print(type(b)) # set
# c = {**a} # {10: 'Rama', 20: 'Sita', 15: 'Rajesh', 18: 'Kiran'}
# print(c) # dict
# print(type(c))
# print(a   is   c) # False
# print(a  ==   c) # True


#10
#  Find  outputs  (Home  work)
# a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh' , 18 : 'Kiran'}
# b = {**a} # {10: 'Rama', 20: 'Sita', 15: 'Rajesh', 18: 'Kiran'}
# print(b)
# print(a  is  b) # False
# print(a  ==  b) # True
# c = a
# print(a  is   c) # True
# print(a  ==  c) # True


#11
# Find  outputs  (Home  work)
# a = {10 : 'Rama' , 20 : 'Sita' , 15 : 'Rajesh'}
# b = {18 : 'Kiran' , 14 : 'Amar' , 20  : 'Manohar'}
# c = {25 : 'Ramesh' , 19 : 'Krishna' , 15 : 'Radha' , 14 : 'Srinivas'}
# d = {*a , *b , *c}
# print(d) # {10, 14, 15, 18, 19, 20, 25}
# print(type(d)) # set
# e = {**a , **b , **c} 
# print(e) # {10: 'Rama', 20: 'Manohar', 15: 'Radha', 18: 'Kiran', 14: 'Srinivas', 25: 'Ramesh', 19: 'Krishna'}
# print(type(e)) # dict

# 12
#  Find  outputs  (Home  work)
# a = {10 : 20 , 30 : 40}
# b = {30 : 50 , 10 : 60}
# # print(a + b)
# c = {**a , **b} 
# print(c) # {10: 60, 30: 50}
# d = a | b
# print(d) # {10: 60, 30: 50}

#13
'''
(Home  work)
Write  a  program  to  create  a  dictionary  with  emp  names  and  salaries

Hint:  Append  each  emp  name  and  salary  to  dictionary  'a'
'''
# def  create_dict(n):
# 	How  to  return  dict  with  user  inputs
# # End  of  the  function
# How  to  read  number  of  employees
# How  to  call  create_dict()  function
# How  to  print  the  result
# a = {}
# def create_dict(n):
#     for _ in range(n):
#         name = input("Enter the name: ")
#         salary = int(input("Enter Salary: "))
#         a[name] = salary
#     return a
# n = int(input("How many employees data you want to Enter: "))
# print(create_dict(n))


#14
''' (Home  work)
Write  a  program  to  convert  a  string  to  dictionary

Input :  "Emp no = 25 , Emp name = Rama  Rao , sal = 10000.0 , gender = m"

What  is  the  output ?  --->  {Emp no : 25 , Emp name  :  Rama Rao , sal : 10000.0 , gender : m}

Hint :  Use  split()  method  twice
'''
# def  str_to_dict(a):
# 	How  to  convert  string  to  dictionary  and  return  dictionary
# # End  of  the  function	
# How  to  read  string
# How  to  call  str_to_dict()  function
# How  to  print  the  result
# def str_to_dict(a):
#     d = {}
#     s = a.split(',')
#     for x in s:
#         comma = x.split('=')
#         d[comma[0]] =comma[1] 
#     return d
# a = input("Enter the string: ")
# print(str_to_dict(a))

 # PYTHON DICTIONARY HOMEWORK
# PROGRAMS 15 TO 36

# 15. len() FUNCTION

a = {'Empno': 25, 'Ename': 'Rama Rao', 'Sal': 1000.65}
print(len(a))

b = {}
print(len(b))


# 16. sum() FUNCTION

a = {10: 20, 30: 40, 50: 60}

print(sum(a.keys()))
print(sum(a.values()))
print(sum(a))

try:
    print(sum(a.items()))
except TypeError as e:
    print(type(e).__name__)


# 17. max() AND min() FUNCTIONS

a = {10: 20, 30: 25, 40: 5, 7: 28, 9: 50}

print(max(a.keys()))
print(min(a.keys()))
print(max(a.values()))
print(min(a.values()))
print(max(a.items()))
print(min(a.items()))
print(max(a))
print(min(a))


# 18. dict() FUNCTION

a = [(10, 'Hyd'), (20, 'Sec'), (15, 'Cyb'), (20, 'Pune')]
b = dict(a)
print(b)

c = (['R', 'Red'], ['G', 'Green'], ['B', 'Blue'], ['G', 'Gray'])
d = dict(c)
print(d)

e = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
try:
    print(dict(e))
except ValueError as error:
    print(type(error).__name__)

f = [[10], [20], [30]]
try:
    print(dict(f))
except ValueError as error:
    print(type(error).__name__)

try:
    print(dict([10, 20]))
except TypeError as error:
    print(type(error).__name__)

g = [[10, [20, 30]], [40, [50, 60]], [70, [80, 90]]]
print(dict(g))

h = [[[10, 20], 30], [[40, 50], 60], [[70, 80], 90]]
print(dict(h))

i = [[(10, 20), 30], [(40, 50), 60], [(70, 80), 90]]
print(dict(i))

j = dict(x=10, y=20, z=15)
print(j)


# 19. sorted() FUNCTION

a = {10: 'Red', 20: 'Green', 15: 'Blue', 18: 'Yellow', 5: 'White'}

b = sorted(a.keys())
print(b)

c = sorted(a.values())
print(c)

d = sorted(a.items())
print(d)

f = sorted(a, reverse=True)
print(f)

print(a)


# 20. SORT DICTIONARY WITH RESPECT TO KEYS

def sort(a):
    b = {}
    for k in sorted(a.keys()):
        b[k] = a[k]
    return b


a = {10: 'A', 20: 'B', 15: 'C', 5: 'D', 12: 'E'}
result = sort(a)
print(result)


# 21. clear() METHOD

a = {10: 20, 30: 40, 50: 60}

print(a)

a.clear()
print(a)

del a

try:
    print(a)
except NameError as error:
    print(type(error).__name__)


# 22. copy() METHOD

a = {'R': 'Red', 'G': 'Green', 'B': 'Blue'}

b = a.copy()

print(b)
print(a is b)
print(a == b)


# 23. keys() METHOD

a = {10: 'Hyd', 20: 'Sec', 15: 'Cyb', 18: 'Pune'}

b = a.keys()

print(b)
print(type(b))

for x in b:
    print(x)


# 24. values() METHOD

a = {10: 'Hyd', 20: 'Sec', 15: 'Cyb', 18: 'Pune'}

b = a.values()

print(b)
print(type(b))

for x in b:
    print(x)


# 25. items() METHOD

a = {10: 'Hyd', 20: 'Sec', 15: 'Cyb', 18: 'Pune'}

b = a.items()

print(b)
print(type(b))

for x in b:
    print(x)

for x, y in b:
    print(x, y, sep=' ... ')


# 26. FIND OUTPUTS - DICTIONARY ITERATION

a = {'AB': 'Hyd', 'CD': 'Sec', 'EF': 'Cyb', 'GH': 'Pune'}

for x, y in a.items():
    print(x, y, sep=' ... ')

print()

for x, y in a.keys():
    print(x, y, sep=' ... ')

print()

for x, y in a:
    print(x, y, sep=' ... ')

print()

for x, y, z in a.values():
    print(x, y, z, sep=' ... ')


# 27. FIND OUTPUTS - DICTIONARY UNPACKING

a = {10: 'Rama', 20: 'Sita', 15: 'Rajesh'}

x, y, z = a.keys()
print(x)
print(y)
print(z)

print()

x, y, z = a.values()
print(x)
print(y)
print(z)

print()

x, y, z = a.items()
print(x)
print(y)
print(z)

print()

(rno1, sname1), (rno2, sname2), (rno3, sname3) = a.items()

print(rno1, sname1)
print(rno2, sname2)
print(rno3, sname3)


# 28. FREQUENCY OF EACH ALPHABET IN A STRING

def frequency(str):
    a = {}
    str = str.upper()

    for ch in str:
        if ch.isalpha():
            a[ch] = a.get(ch, 0) + 1

    b = {}

    for ch in sorted(a):
        b[ch] = a[ch]

    return b


s = input('Enter string: ')
result = frequency(s)
print(result)


# 29. FIND OUTPUTS - update() METHOD

a = [('R', 'Red'), ('G', 'Green'), ('B', 'Blue')]

b = {'Y': 'Yellow', 'G': 'Gray'}

b.update(a)
print(b)

try:
    a.update(b)
except AttributeError as error:
    print(type(error).__name__)


# 30. FIND OUTPUTS - update() WITH NESTED SEQUENCES

a = [(10, 20, 30), (40, 50, 60), (70, 80, 90)]

b = {}

try:
    b.update(a)
    print(b)
except ValueError as error:
    print(type(error).__name__)

c = [(10,), (20,), (30,)]

try:
    b.update(c)
    print(b)
except ValueError as error:
    print(type(error).__name__)


# 31. DICTIONARY COMPREHENSION - CUBE OF NUMBERS

d = {x: x ** 3 for x in range(5)}

print(d)
print(type(d))


# 32. DICTIONARY COMPREHENSION - DOUBLE OF NUMBERS

d = {x: 2 * x for x in range(5)}

print(d)


# 33. DICTIONARY COMPREHENSION - CONDITIONAL FILTERING

a = {
    10: 'Rama',
    15: 'Sita',
    18: 'Rajesh',
    17: 'Kiran',
    12: 'Rama Rao'
}

b = {k: v for k, v in a.items() if k % 2 != 0}
print(b)

c = {k: a[k] for k in a if a[k].startswith('R')}
print(c)


# 34. NESTED DICTIONARY COMPREHENSION

a = {
    i: j
    for i in range(5, 10)
    for j in range(i, 30)
}

print(a)


# 35. CONVERT ARABIC NUMBER TO ROMAN NUMBER

def arabic_roman(n):
    values = [
        (1000, 'M'),
        (900, 'CM'),
        (500, 'D'),
        (400, 'CD'),
        (100, 'C'),
        (90, 'XC'),
        (50, 'L'),
        (40, 'XL'),
        (10, 'X'),
        (9, 'IX'),
        (5, 'V'),
        (4, 'IV'),
        (1, 'I')
    ]

    s = ''

    for value, symbol in values:
        x = n // value
        s = s + symbol * x
        n = n % value

    return s


n = int(input('Enter Arabic number: '))
result = arabic_roman(n)
print(result)


# 36. CONVERT ROMAN NUMBER TO ARABIC NUMBER

def roman_arabic(roman):
    values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    total = 0
    prev = 0

    for ch in reversed(roman.upper()):
        value = values[ch]

        if value >= prev:
            total = total + value
        else:
            total = total - value

        prev = value

    return total


roman = input('Enter Roman number: ')
result = roman_arabic(roman)
print(result)   