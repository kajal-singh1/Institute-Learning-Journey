#1
# Find outputs (Home work)
a = [25, 10.8, 'Hyd', True, 3 + 4j, None, 'Hyd', 25]
print(a) # [25, 10.8, 'Hyd', True, (3+4j), None, 'Hyd', 25]
print(*a) # 25 10.8 Hyd True (3+4j) None Hyd 25
print(type(a)) # <class 'list'>
print(id(a)) # address of the object
print(len(a)) # 8
a[2] = 'Sec'
print(a) # [25, 10.8, 'Sec', True, (3+4j), None, 'Hyd', 25]
print(a[2:5]) # ['Sec', True, (3+4j)]


#2
# append() and remove() methods (Home work)
a = []
print(a) # []

a.append(25)
a.append(10.8)
a.append('Hyd')
a.append(True)
print(a) # [25, 10.8, 'Hyd', True]

a.remove('Hyd')
print(a) # [25, 10.8, True]

a.remove(25)
print(a) # [10.8, True]


#3
# Find outputs (Home work)
a = [25, 10.8, 'Hyd']
print(a) # [25, 10.8, 'Hyd']
print(id(a)) # address of the object

print(a * 3) # [25, 10.8, 'Hyd', 25, 10.8, 'Hyd', 25, 10.8, 'Hyd']
print(a * 2) # [25, 10.8, 'Hyd', 25, 10.8, 'Hyd']
print(a * 1) # [25, 10.8, 'Hyd']
print(a * 0) # []
print(a * -1) # []

# print(a * 4.0) # TypeError

a = a * 3
print(a) # [25, 10.8, 'Hyd', 25, 10.8, 'Hyd', 25, 10.8, 'Hyd']
print(id(a)) # address of the new list object

a = [25]
print(a, id(a)) # [25] and its address

# print(a * a) # TypeError


#4
# list() function demo program (Home work)
a = list('Hyd')
print(a) # ['H', 'y', 'd']
print(type(a)) # <class 'list'>
print(len(a)) # 3

b = (10, 20, 15, 18)
print(list(b)) # [10, 20, 15, 18]

print(list(range(5))) # [0, 1, 2, 3, 4]

# print(list(25)) # TypeError


# list() function
'''
1) What does list(sequence) do?
   ---> Converts a sequence into a list.

2) Is list(non-sequence) valid?
   ---> No, if the object is not iterable.

3) What does list() with no arguments do?
   ---> Returns an empty list i.e. [].

4) Finally, list() function does typecasting.
'''


#5
# Find outputs (Home work)
a = []
print(type(a)) # <class 'list'>
print(a) # []
print(len(a)) # 0

b = list()
print(b) # []
print(len(b)) # 0

#6
# Tricky program - Find outputs (Home work)
#    0     1    2    3    4
a = [10, 20, 30, 40, 50]
print(a, id(a)) # [10, 20, 30, 40, 50] and its address

a[1:4] = [60, 70]
print(a, id(a)) # [10, 60, 70, 50]

a[2:4] = [100, 200, 300]
print(a, id(a)) # [10, 60, 100, 200, 300]


#7
# List packing
a = 25
b = 10.8
c = 'Hyd'
d = True
e = [a, b, c, d]
print(e) # [25, 10.8, 'Hyd', True]
print(type(e)) # <class 'list'>


#8
# List unpacking
lst = [25, 10.8, 'Hyd', True]
a, b, c, d = lst

print('a : ', a) # a : 25
print('b : ', b) # b : 10.8
print('c : ', c) # c : Hyd
print('d : ', d) # d : True

# x, y, z = *lst # Error
# x, y, z = lst # Error: too many values to unpack
# a, b, c, d, e = lst # Error: not enough values to unpack


#9
# Find outputs (Home work)
lst = [25, 10.8, 3+4j, 'Hyd', True, None, 10.8, 'Hyd']
x, y = lst[3:5]

print('x : ', x) # x : Hyd
print('y : ', y) # y : True

for x in lst[2:7]:
    print(x)

''' 
(3+4j)
Hyd
True
None
10.8
'''


#10
# Find outputs (Home work)
a = (25, 10.8, 'Hyd', True, 3+4j, None, 'Hyd', 25)

print(a) # (25, 10.8, 'Hyd', True, (3+4j), None, 'Hyd', 25)
print(*a) # 25 10.8 Hyd True (3+4j) None Hyd 25
print(type(a)) # <class 'tuple'>
print(len(a)) # 8
print(a[2:5]) # ('Hyd', True, (3+4j))
print(*a[2:5]) # Hyd True (3+4j)

# a[2] = 'Sec' # Error: tuple is immutable
# a.append('Sec') # Error
# a.remove('Hyd') # Error

a = 10, 20, 30
print(a) # (10, 20, 30)
print(a * 2) # (10, 20, 30, 10, 20, 30)

a = 40, 50, 60,
print(a) # (40, 50, 60)
print(type(a)) # <class 'tuple'>


#11
# tuple() function demo program (Home work)
a = tuple('Hyd')
print(a) # ('H', 'y', 'd')
print(type(a)) # <class 'tuple'>
print(len(a)) # 3

b = [10, 20, 15, 18]
print(tuple(b)) # (10, 20, 15, 18)

print(tuple(range(5))) # (0, 1, 2, 3, 4)

# print(tuple(25)) # TypeError: int object is not iterable


#12
# Find outputs (Home work)
a = ()
print(type(a)) # <class 'tuple'>
print(a) # ()
print(len(a)) # 0

b = tuple()
print(b) # ()
print(len(b)) # 0


#13
# Tricky program - Find outputs (Home work)
a = (10, 20, 30)
print(a) # (10, 20, 30)
print(id(a)) # address of the object

a = a * 2
print(a) # (10, 20, 30, 10, 20, 30)
print(id(a)) # address of the new tuple object


#14
# Find outputs (Home work)
a = 25
b = 10.8
c = 'Hyd'
d = True

x = a, b, c, d
print(x) # (25, 10.8, 'Hyd', True)
print(type(x)) # <class 'tuple'>


#15
# Find outputs (Home work)
tpl = 25, 10.8, 'Hyd', True
a, b, c, d = tpl

print(a) # 25
print(b) # 10.8
print(c) # Hyd
print(d) # True

# p, q, r, s = *tpl # Error
# x, y, z = tpl # Error: too many values to unpack
# m, n, o, p, r = tpl # Error: not enough values to unpack


#16
# Set object demo program (Home work)
a = {25, 10.8, 'Hyd', True, 3+4j, None, 25, 'Hyd'}

print(a) # Set containing unique elements (order may vary)
print(type(a)) # <class 'set'>
print(len(a)) # 6

# print(a[2]) # Error: set is not subscriptable
# print(a[1:4]) # Error
# a[2] = 'Sec' # Error
# print(a * 2) # Error
# print(a * a) # Error


#17
# Tricky program - Find outputs (Home work)
a = {1, 'Hyd', False, True, 0.0, '', 1.0, 0}

print(a) # {1, 'Hyd', False, ''}
print(len(a)) # 4
print(type(a)) # <class 'set'>


#18
# set() function demo program
a = set('Rama rAo')
print(a) # Unique characters: {'R', 'a', 'm', ' ', 'r', 'A', 'o'}
print(len(a)) # 7

print(set([10, 20, 15, 20])) # {10, 20, 15}
print(set((25, 10.8, 'Hyd', 10.8))) # {25, 10.8, 'Hyd'}
print(set(range(10, 20, 3))) # {10, 13, 16, 19}

# print(set(25)) # Error
# print(set([25, 10.8, [], 'Hyd'])) # Error: unhashable type


#19
# Find outputs (Home work)
a = []
b = ()
c = {}
d = set()

print(type(a)) # <class 'list'>
print(type(b)) # <class 'tuple'>
print(type(c)) # <class 'dict'>
print(type(d)) # <class 'set'>

print(a) # []
print(b) # ()
print(c) # {}
print(d) # set()


#20
# Tricky program - add() and remove() methods (Home work)
a = set()

a.add(25)
a.add(10.8)
a.add('Hyd')
a.add(True)
a.add(None)
a.add('Hyd')
a.add(1)

print(a) # Unique elements: {25, 10.8, 'Hyd', True, None}
print(len(a)) # 5

a.remove(25)
print(a) # {10.8, 'Hyd', True, None}

# a.append(100) # Error
# a.add(set()) # Error: unhashable type

a.add(())
# a.add([]) # Error: unhashable type

print(a) # {10.8, 'Hyd', True, None, ()}

# a.add({}) # Error: unhashable type


#21
# Find outputs (Home work)
a = {10: 'Hyd', 10: 'Sec'}

print(a) # {10: 'Sec'}
print(len(a)) # 1

b = {
    'R': 'Red',
    'G': 'Green',
    'B': 'Blue',
    'Y': 'Yellow',
    'G': 'Gray',
    'B': 'Black'
}

print(b) # {'R': 'Red', 'G': 'Gray', 'B': 'Black', 'Y': 'Yellow'}
print(len(b)) # 4


#22
# Tricky program - Find output (Home work)
a = {True: 'Yes', 1: 'No', 1.0: 'May be'}

print(a) # {True: 'May be'}
print(len(a)) # 1


#23
# Find outputs (Home work)
# a = {[]: 25} # Error: unhashable type
b = {(): 25}
print(b) # {(): 25}

# c = {{}: 25} # Error: unhashable type

d = {'Ramesh': [9948250500, 9848565090, 9440250404]}
print(d) # {'Ramesh': [9948250500, 9848565090, 9440250404]}
print(len(d)) # 1

# e = {set(): 10.8} # Error: unhashable type


#24
# Find outputs (Home work)
a = {}
print(type(a)) # <class 'dict'>
print(len(a)) # 0
print(a) # {}

b = dict()
print(type(b)) # <class 'dict'>
print(len(b)) # 0
print(b) # {}


#25
# How to print dictionary in different ways
a = {10: 'Ramesh', 20: 'Kiran', 15: 'Amar', 18: 'Sita'}

# Print complete dictionary
print('Dictionary with print function:', a)

# Print keys of dictionary
print('Keys of dictionary:', a.keys())

# Iterate through each key using for loop
for x in a:
    print(x)

# Print values of dictionary
print('Values of dictionary:', a.values())

# Iterate through each value using for loop
for x in a:
    print(a[x])

# Print key-value pairs
print('Tuples of dict_items object:', a.items())

# Iterate through each tuple using for loop
for x, y in a.items():
    print(x, y)

# Print elements of each tuple
for x in a.items():
    print(x)

# Print keys and values together
print('Keys and values of dictionary:', a.keys(), a.values())

# Print each key and corresponding value
for x, y in a.items():
    print(x, y)

#26
# Slice  demo  program (Home  work)
#        0      1          2         3         4        5        6        7
list = [25 ,    10.8 ,  3 + 4j , 'Hyd' ,    True ,   None ,     10.8 , 'Hyd']
#       -8     -7       -6        -5         -4      -3       -2        -1
print(list[2 : 7]) # list[2 : 7 : 1] => List from indexes 2 to 6 in steps of 1 i.e. [3 + 4j , 'Hyd' , True , None, 10.8]
print(list[ : : ]) # list[0 : 8 : 1] => List from indexes 0 to 7 in steps of 1 i.e. [25 , 10.8 ,3 + 4j ,'Hyd' ,True ,None, 10.8, 'Hyd']
print(list[:])# list[0 : 8 : 1] ---> List from indexes 0 to 7  in steps of 1 i.e.[25 , 10.8 , 3 + 4j , 'Hyd' , True , None , 10.8 , 'Hyd']
print(list[ : : -1]) # list[-1: -9 : -1]=>List from indexes -1 to -9 in steps of -1 i.e.['Hyd', 10.8, None, True, Hyd, 3+4j, 10.8, 25]
print(list[ : : 2]) # list[0 : 8 : 2] => List from indexes 0 to 8 in steps of 2 i.e. [25 , 3 + 4j ,True , 10.8]
print(list[1 : : 2]) # list[1 : 8 : 1] => List from indexes 1 to 8 in steps of 3 i.e. [ 10.8 ,'Hyd' ,None, 'Hyd']
print(list[ : : -2]) #  list[-1 : -9 : -2]  --->  List  from  indexes  -1   to  -8   in  steps  of  -2  i.e. ['Hyd' , None , 'Hyd' , 10.8]
print(list[-2 : : -2])# list[-2: -9 : -2] => List from indexes -2 to -9 in steps of -2 i.e. [10.8, True, (3+4j), 25]
print(list[1 : 4]) # list[1 : 4 : 1] => List from indexes 1 to 3 in steps of 1 i.e. [10.8, 3 + 4j , 'Hyd' ]
print(list[-4 : -1]) # list[-4 : -1 : 1] => List from indexes -4 to -1 in steps of 1 i.e. [True, None , 10.8 ]
print(list[3 : -3]) # list[3 : -3 : 1] => List from indexes 3 to -2 in steps of -3 i.e. ['Hyd', True]
print(list[2 : -5]) # list[2 : -5 : 1] => List from indexes 1 to 5 in steps of 1 i.e. [(3 + 4j)]
print(list[-1:-5]) # # list[-1 : -5 : 1] => List from indexes -1 to -5 in steps of 1 i.e. []

#27
#  Find  outputs  (Home  work)
# a =  [25] 
# print(a[1]) # Error 
# print(a[1:]) # []

#28
#  Tricky  program
#  Find  outputs  (Home  work)
#    0     1    2    3    4
a = [10 , 20 , 30 , 40 , 50]
print(a , id(a)) # [10,20,30,40,50] its address
a[1 : 4] = [60 , 70] # [20,30,40] = [60,70]
print(a , id(a)) # [10,60,70,50]
a[2: 4] = [100 , 200 ,  300] # [70 , 50 ] = [100 , 200 ,  300]
print(a , id(a)) # [10,60,100,200,300]

#29
# Find outputs (Home work)
a = (25)
b = 25,
c = 25
d = (25,)

print(type(a)) # <class 'int'>
print(type(b)) # <class 'tuple'>
print(type(c)) # <class 'int'>
print(type(d)) # <class 'tuple'>

print(a * 4) # 100
print(b * 4) # (25, 25, 25, 25)
print(c * 4) # 100
print(d * 4) # (25, 25, 25, 25)

#30
# Find outputs (Home work)
print((32, 40.6, [39, 54.8], 'Hyd'))
# (32, 40.6, [39, 54.8], 'Hyd')

# print({(32, 40.6, [39, 54.8], 'Hyd')})
# Error: unhashable type: 'list'

#31
# How to print set in two different ways (Home work)
a = {25, True, 'Hyd', 10.8}

print('Set with print function:', a)

print('Iterate through set with for loop')
for x in a:
    print(x)


#31
# Find outputs (Home work)
a = 'Hyd'
b = True
c = 25
d = 1
e = 'Hyd'

s = {a, b, c, d, e}

print(s) # {'Hyd', True, 25}
print(len(s)) # 3
print(type(s)) # <class 'set'>


#32
# Find outputs (Home work)
s = {'Hyd', 25, True, 10.8}

print(s) # Set containing 4 unique elements

a, b, c, d = s

print(a) # Depends on set iteration order
print(b) # Depends on set iteration order
print(c) # Depends on set iteration order
print(d) # Depends on set iteration order


#33
# Find outputs (Home work)
a = {10: 'Ramesh', 20: 'Kiran', 15: 'Amar', 18: 'Sita'}

print(a) # {10: 'Ramesh', 20: 'Kiran', 15: 'Amar', 18: 'Sita'}
print(type(a)) # <class 'dict'>

print('How to print value of key 10:', a[10]) # Ramesh
print('How to print value of key 20:', a[20]) # Kiran
print('How to print value of key 15:', a[15]) # Amar
print('How to print value of key 18:', a[18]) # Sita

# print(a[19]) # Error: KeyError
# print(a[0]) # Error: KeyError
# print(a['Amar']) # Error: KeyError

a[15] = 'Krishna' # Modify value of key 15
del a[20] # Remove key 20 and its value
a[25] = 'Vamsi' # Add new key-value pair

print(a) # {10: 'Ramesh', 15: 'Krishna', 18: 'Sita', 25: 'Vamsi'}
print(len(a)) # 4

# print(a * 2) # Error: dictionary cannot be multiplied