#1 Find outputs - Set with print() statements

a = {
    print('Hyd'),
    print('Sec'),
    print('Cyb')
}
print(type(a))  # <class 'set'>
print(a)        # {None}
print(len(a))   # 1


#2 Anonymous object demo program

_ = 25
print(_)        # 25
print(type(_))  # <class 'int'>
print(id(_))    # Memory identity

a, _, c = 10, 20, 30
print(a)        # 10
print(_)        # 20
print(c)        # 30

for _ in range(5):
    print(_, 'Hello')


#3 Find outputs - Reassigning variables

a = 25
print(a, id(a))

a = 35
print(a, id(a))


#4 Find outputs - Different data types and id()

a = 25.7
print(a, id(a))

a = 35.6
print(a, id(a))

b = True
print(b, id(b))

b = False
print(b, id(b))

c = None
print(c, id(c))

c = None
print(c, id(c))


#5 Find outputs - Immutable objects

a = 'Hyd'
print(a, id(a))
# a[1] = 'e'  # Error: strings are immutable

a = 'Sec'
print(a, id(a))

b = (10, 20, 15, 18)
print(b, id(b))
# b[2] = 19  # Error: tuples are immutable

b = (30, 40, 35, 32)
print(b, id(b))

c = range(5)
print(id(c))
# c[3] = 10  # Error: range objects are immutable

c = range(5)
print(id(c))


#6 Find outputs - is operator

a = [10, 20, 15, 18]
b = [10, 20, 15, 18]
print(a is b)  # False

c = {10: 20, 30: 40}
d = {10: 20, 30: 40}
print(c is d)  # False

e = (10, 20, 15, 18)
f = (10, 20, 15, 18)
print(e is f)  # May be True due to implementation optimizations

g = {10, 20, 15, 18}
h = {10, 20, 15, 18}
print(g is h)  # False


#7 Find outputs - Addition operator

print(10 + 20)  # 30
print(10.8 + 20.6)  # 31.4
print(3 + 4j + 5 + 6j)  # (8+10j)
print(True + False)  # 1

print('Hyder' + 'abad')  # Hyderabad
print('Sankar' + 'Dayal' + 'Sarma')  # SankarDayalSarma
print('10' + '20')  # 1020

print([10, 20, 30] + [1, 2, 3])
# [10, 20, 30, 1, 2, 3]

print((25, 10.8, 'Hyd') + (3 + 4j, True, None))
# (25, 10.8, 'Hyd', (3+4j), True, None)

# print({10, 20} + {30, 40})  # TypeError
# print({10: 'Hyd'} + {20: 'Sec'})  # TypeError
# print(range(4) + range(5))  # TypeError
# print(10 + '20')  # TypeError
# print([10, 20, 30] + 5)  # TypeError
# print([10, 20, 30] + (40, 50, 60))  # TypeError


#8 Find outputs - Multiplication operator

print(25 * 3)  # 75
print(10.8 * 25.6)  # 276.48
print(True * False)  # 0

print((3 + 4j) * (5 + 6j))  # (-9+38j)
print(3 + 4j * 5 + 6j)  # (3+26j)

print('25' * 3)  # 252525
print(3 * '25')  # 252525
print('Hyd' * 4)  # HydHydHydHyd

print([10, 20, 15] * 2)
# [10, 20, 15, 10, 20, 15]

print((25, 10.8, 'Hyd', True) * 3)
# (25, 10.8, 'Hyd', True, 25, 10.8, 'Hyd', True, 25, 10.8, 'Hyd', True)

# print([10, 20, 15] * 3.0)  # TypeError
# print({10, 20, 15} * 2)  # TypeError
# print({10: 20, 30: 40} * 2)  # TypeError
# print([10] * [20])  # TypeError


#9 / operator demo program

print(9.0 / 2)  # 4.5
print(9 / 2.0)  # 4.5
print(9.0 / 2.0)  # 4.5
print(9 / 2)  # 4.5
print(10.5 / 2)  # 5.25
print(10 / 3)  # 3.3333333333333335
print(10 / 2)  # 5.0


#10 // operator demo program

print(9 // 2)  # 4
print(9.0 // 2)  # 4.0
print(9 // 2.0)  # 4.0
print(9.0 // 2.0)  # 4.0
print(10.5 // 2)  # 5.0
print(10 // 3)  # 3
print(10.0 // 3)  # 3.0
print(8.5 // 3)  # 2.0
print(18 // 4)  # 4
print(-18 // 4)  # -5
print(-(18 // 4))  # -4


#11 Find outputs - Division by zero

# print(7 / 0)  # ZeroDivisionError
# print(7 // 0)  # ZeroDivisionError
# print(7 % 0)  # ZeroDivisionError


#12 ** operator demo program
print(3 ** 4)  # 81
print(10 ** -2)  # 0.01
print(4 * 3 * 2)  # 24
print(3 + 4 * 5 - 32 / 2 ** 3)  # 19.0

#13
#findOutputs
a = 25.7
print(a, id(a)) # 25.7 , its address
a = True
print(a, id(a)) # True , its address
a =25.6
print(a, id(a)) #35.6 , its address