#1
#  Variable  number  of  arguments  demo  program
# def   f1(*t):
# 	print(t)
# 	print(type(t))
# 	print(len(t))
# 	print()
# # End  of  the  function
# f1(10 , 20 , 15 , 18) # (10 , 20 , 15 , 18) <class typle> 4
# f1() # () <class typle> 1
# f1([10 , 20] , (30 , 40 , 50) , {60 , 70 , 80 , 90}) # ([10 , 20] , (30 , 40 , 50) , {60 , 70 , 80 , 90}) <class typle> 3
# f1('Hyd') # ('Hyd') <class typle> 1
# tpl = (100 , 200 , 150) # ((100 , 200 , 150)) <class typle> 1
# f1(tpl)
# f1(t = (10 , 20 , 30)) # Error

# #2
# #Find  outputs (Home  work)
# def   f1(a = 25  , *b):
#         print(F'a : {a}  \t   b  :  {b} ')
# # End  of  the  function
# f1(10 , 20 , 30 , 40) #a : 10  b  :  20 , 30 , 40
# f1(50 , 60) #a : 50  b  :  60
# f1(70) # #a : 70  b  :  0
# f1(a = 80) #a : 80  b  :  0
# f1(b = (10 , 20 , 30) , a = 40) #a : 40  b  : (10 , 20 , 30)
# f1() # a : 25  b  :  0
# f1(a = 10 , (20 , 30 , 40)) # Error 
# f1(25 , b = (10 , 20 , 30)) #a : 25  b  : (10 , 20 , 30)
# f1(25 , a = (10 , 20 , 30)) # a: (10 , 20 , 30) b: 25
# f1((10 , 20 , 30) , 10 , 20 , 30) # a:(10 , 20 , 30) b:10 , 20 , 30
# f1(a = (10 , 20 , 30) , 10 , 20 , 30)#error

#3
'''
Write  a  function  to  determine  average  of  arguments  passed  to  the  function (Home  work)
tpl = (10 , 20 , 15 , 18)
sum(tpl) = 10 + 20 + 15 + 18 = 63
'''
def  avg(*a):
	avg = sum(a)/len(a)
	return avg
# End  of  the  function
print(avg(10 , 20 , 15 , 18))  #  (10 + 20 + 15 + 18) / 4
print(avg(25 , 10.8 , True))
print(avg(10.8 , 20.6 , 15.2 , 14.9 , 9.8))
# print(avg())
print(avg(25))
print(avg(3 + 4j , 5 + 6j))
tpl = (10 , 20 , 15 , 18)
# print(avg(tpl))

#4
'''
Write  a  function  to  concatenate  strings  passed  to  the  function ? (Home  work)
1) tpl = ('Hyd' , 'is' , 'green' , 'city')
    ' ' . join(tpl) = 'Hyd  is  green city'
	
2) tpl = (1 , 2 , 3)
    '' . join(tpl)  raises  error
'''
# def  concat(*a):
# 	return ' ' . join(a)
	
# # End   of  the   function
# print(concat('Sankar', 'Dayal', 'Sarma'))  # Sankar Dayal Sarma
# print(concat('Hyd', 'Is', 'Green', 'City'))
# print(concat('Python', 'Is', 'A', 'Great', 'Language'))
# print(concat())
# print(concat('Python'))
# print(concat(1, 2, 3))

#5
# Find  outputs (Home  work)
def    f1(*a , b):
	print(F'a  :  {a}   \t   b  :  {b}')
# End  of  the  function
f1(10 , 20 , 30 , b = 40) # a:(10 , 20 , 30)  b:40
f1(50 , b = 60) # a:(50,) b:60
f1(b = 70) # a:(), b:70
# f1(b = 10 , a = (20 , 30 , 40)) # error
# f1(b = 10 , (20 , 30 , 40)) # error
# f1() #error
# f1(10 , 20 , 30 , (10 , 20 , 30)) # error
# f1(10 , 20 , 30 , 40) # Error
# f1(25)# error
f1(10 , 20 , 30 , b = (10 , 20 , 30)) #a:  10 , 20 , 30 b:(10 , 20 , 30)

#6
#Find  outputs (Home  work)
def   f1(a , *b , c):
        print(F'a  :  {a}  \t  b  :  {b}  \t  c  :  {c}')
# End  of  the  function
f1(10 , 20 , 30 , 40 , c = 50) #a:10 b:(20 , 30 , 40) c:50
f1(60 , 70 , c = 80) # a:60 b:(70,) c:80
f1(90 , c = 100) #a:90 b:() c: 100
# f1(a = 1 , 2 , c = 3) # error
# f1(1 , 2 , 3) # error
# f1(a = 1 , b = 2 , c = 3) # error
# f1(a = 25 , 100 , 200 , 300 , c = 35) # error

#7
# Which  of  the  following  are  valid  ?  (Home  work)
# def   f1(*a , *b): # errror
#         pass
def  f2(*a , b): #PA only, can be PA or KA
        pass
def  f3(a , *b): #can be KA or PA only, only PA
        pass
def  f4(a , b): # can be PA or KA for both
        pass
def    f5(a , *b , c): # can be PAor KA , only PA's , PA or KA
        pass
# def   f6( * , a , *b , c):
    #    pass
# def   f7(a , *b , c ,  /):
    #    pass
    
#8
# Find  outputs  (Home  work)
def  f1(*a):
	print(a) #([10, 20], {40, 30}, (50, 60))
	print(type(a))#<class 'tuple'>
	for  x  in  a:
		print(x) # [10, 20] <class 'list'> {40, 30} <class 'set'> (50, 60)<class 'tuple'>
		print(type(x))
# End  of  the  function
f1([10 , 20] , {30 , 40} , (50 , 60))

#9
# Variable  number  of  keyword  arguments  demo  program
def   disp(**a):
	print('Results')
	print(type(a))
	print(a)
	print()
# End  of  the  function
disp(RollNo = 10 , StudName = 'Rama  Rao')
disp(EmpNo = 25 , EmpName = 'Sita' , Salary = 10000.0)
disp(AcNo = 30 , CustName = 'Kiran' , Balance = 20000.0 , Gender = 'm')
disp()
#Output
# Results
# <class 'dict'>
# {'EmpNo': 25, 'EmpName': 'Sita', 'Salary': 10000.0}

# Results
# <class 'dict'>
# {'AcNo': 30, 'CustName': 'Kiran', 'Balance': 20000.0, 'Gender': 'm'}

# Results
# <class 'dict'>
# {}

#10
# Find  outputs  (Home  work)
def  f1(**a):
	print('Results')
	for  k , v   in   a . items():
		print(k , v , sep = ' ... ')
# End  of  the  function
f1(Empno = 25 , Empname = 'Rama  Rao' , Salary = 10000.0 , Gender = 'm')
f1()
#opts
# Results
# Empno ... 25
# Empname ... Rama  Rao
# Salary ... 10000.0
# Gender ... m
# Results

#11
# Find  outputs (Home  work)
def   f1(*a):
	print(type(a))
	print(a)
def   f2(**a):
	print(type(a))
	print(a)
# End  of  the  function
f1(25 , 10.8 , 'Hyd' , True)
print()
f2(EmpNum = 25 , EmpName =  'Sita' , Salary = 10000.0)
#opts
# <class 'tuple'>
# (25, 10.8, 'Hyd', True)

# <class 'dict'>
# {'EmpNum': 25, 'EmpName': 'Sita', 'Salary': 10000.0}

#12
#  Find  outputs (Home work)
def   f1(empno , ename , sal):
	print(F'Emp  Number  :  {empno}  \t  Emp  Name  :  {ename}  \t  Salary  :	{sal}')
def   f2(**a):
	print(a)
# End  of  the  function
f1(empno = 25 , ename = 'Sita' , sal = 10000.0) # Emp  Number  :  25        Emp  Name  :  Sita      Salary  :     10000.0
# f1(eno = 25 , empname = 'Sita' , salary = 10000.0)  
f2(empno = 25 , ename = 'Sita' , sal = 10000.0) # {'empno': 25, 'ename': 'Sita', 'sal': 10000.0}
f2(eno = 25 , empname = 'Sita' , salary = 10000.0) # {'eno': 25, 'empname': 'Sita', 'salary': 10000.0}

#13
# Find  outputs   (Home  work)
def    f1(a ,  *b , **c):
	print(a)
	if   b:
		print(b)
	if  c:
		print(c)
# End  of  the  function
f1(25) # 25 () {}
print()
f1('Hyd' , 10 , 20 , 30) # 'Hyd' (10 , 20 , 30)) {}
print()
f1(10.8 , 25 , 'Hyd' , True , EmpNo = 12 , EmpName = 'Rama  Rao' , Salary = 10000.0) 
# 10.8
# (25, 'Hyd', True)
# {'EmpNo': 12, 'EmpName': 'Rama  Rao', 'Salary': 10000.0}

#14
#Find  outputs (Home  work)
a = 10
def   f1():
	b = 40
	print('a : ' , a) # a :  10
	print('b : ' , b) # b :  20
	print('c : ' , c) # c :  30
	print()
# End  of  f1()  function
b = 20
def    f2():
	a = 50
	print('a : ' , a) # a :  11
	print('b : ' , b) # b :  40
	print('c : ' , c) # c :  31
# End  of  f2()  function
c = 30
print('a : ' , a) # a :  50
print('b : ' , b) # b :  22
print('c : ' , c) # c :  32
print()
a +=  1
b +=  1
c +=  1
f1()
a +=  1
b +=  1
c +=  1
f2()
print('Bye') # Bye

#15
# Find  outputs (Home  work)
def   f1():
	a = 20
	print(a) # 20
	a += 1
#End  of  the  function
a = 10
print(a) # 10
a += 1 #11
f1()
print(a) #11

#16
# Find  outputs  (Home  work)
def   f1():
	a = 20
	print(a) #20
	dict = globals()
	print(dict['a'])
	a = 30
	dict['a'] = 40
#  End  of  f1()  function
a = 10
print(a) # 10
a += 1 # 11
f1()
print(a) # 40

#17
# Find  outputs (Home  work)
x = 10
def   f1():
	print(x) # 10
	print(globals()['x']) ## 10
# end of the function
f1()

#18. Find outputs - globals() demo program
def f1():
    a = 40
    b = 50
    c = 60
    print(a, b, c)              # 40 50 60

    dict = globals()
    print(dict['a'], dict['b'], dict['c'])  # 10 20 30

    dict['a'] = 100
    dict['b'] = 200
    dict['c'] = 300
def f2():
    print(a, b, c)              # 100 200 300
a = 10
b = 20
c = 30
f1()
f2()
# Output:
# 40 50 60
# 10 20 30
# 100 200 300


#19. Find outputs - global keyword demo program
def f1():
    x = 20
    print(x)                    # 20
def f2():
    global x
    x = 30
    print(x)                    # 30
    x += 1                      # Global x becomes 31
def f3():
    global y
    y = 40
    print(y)                    # 40
    y += 1                      # Global y becomes 41
def f4():
    x = 50
    # global x                 # SyntaxError: global declaration must
                                # come before assigning to x in this function
x = 10
print(x)                        # 10
x += 1                          # x = 11
f1()
print(x)                        # 11
f2()
print(x)                        # 31
x += 1                          # x = 32
f3()
print(y)                        # 41

# f4()                          # The function itself has a SyntaxError
print(x)                        # This line is not reached in the original
                                # program because the SyntaxError prevents
                                # the entire program from executing.

# Important:
# As originally written, the complete program produces no output.
# Python detects the SyntaxError before executing any statement.


#20. Find outputs - global keyword
def f1():
    global a
    a = 20
    print(a)                    # 20
    print(globals()['a'])       # 20
    a = 30
a = 10
print(a)                        # 10
f1()
print(a)                        # 30
# Output:
# 10
# 20
# 20
# 30


#21. Find outputs - global keyword and globals()
def f1():
    global a
    a = 10
    print(a)                    # 10
    a = 20

def f2():
    global a
    print(a)                    # 20
    a = 30

def f3():
    print(a)                    # 30
    globals()['a'] = 40
f1()
f2()
f3()
print(a)                        # 40

# Output:
# 10
# 20
# 30
# 40


#22. Find outputs - local variable and global variable
def f1():
    global a
    a = 10
    print(a)                    # 10
    a = 20

def f2():
    print(a)
    a = 30                      # Makes a a local variable in f2()

def f3():
    print(a)
    globals()['a'] = 40
f1()
f2()                            # UnboundLocalError occurs here
f3()                            # Not executed
print(a)                        # Not executed

# Output:
# 10
# UnboundLocalError:
# cannot access local variable 'a' where it is not associated
# with a value


#23. Find outputs - global keyword
def f1():
    a = 10
    # global a                  # SyntaxError: name 'a' is assigned
                                # before global declaration
    print(a)
    global b
    b = 20
# f1()
# print(a)
# print(b)

# Output:
# No output.
# The program has a SyntaxError because a is assigned before
# the global declaration inside f1().


#24. Find outputs - global variable increment
def f1():
    global a
    print(a)                    # 11
    a += 1                      # a = 12

def f2():
    global a
    print(a)                    # 13
    a += 1                      # a = 14
a = 10
print(a)                        # 10
a += 1                          # a = 11
f1()
print(a)                        # 12
a += 1                          # a = 13
f2()
print(a)                        # 14
# Output:
# 10
# 11
# 12
# 13
# 14


#25. Find outputs - local variable error
def f1():
    a = 20
    print(a)                    # 20
def f2():
    print(a)                    # UnboundLocalError
    a += 1                      # Makes a a local variable in f2()
a = 10
print(a)                        # 10
f1()
a += 1                          # a = 11
f2()                            # Error occurs here
print(a)                        # Not executed
# Output:
# 10
# 20
# UnboundLocalError:
# cannot access local variable 'a' where it is not associated
# with a value


#26. Find outputs - globals() and local variable
def f1():
    x = x + 5
    # UnboundLocalError:
    # x is treated as a local variable because it is assigned here,
    # but its value is not initialized before using it.
def f2():
    x = globals()['x'] + 5
    print(x)                    # 15
x = 10
f1()                            # UnboundLocalError occurs here
f2()                            # Not executed
print(x)                        # Not executed
# Output:
# UnboundLocalError:
# cannot access local variable 'x' where it is not associated
# with a value

#27
# Find  outputs (Home  work)
def  f1():
	x = 20
	print(x) #20
	print(globals()['x']) # 20
# End  of  the  function
f1()

#28
# Find outputs (Home  work)
def  f1():
	a = 20
	# global   a
	print(a) # 20
	print(globals()['a']) # 20
	a = 30
	globals()['a'] = 40 # 40
#  End  of  f1()   function
a = 10
print(a) # 10
a += 1 # 11
f1()
print(a) # 40

#29
# Find outputs (Home  work)
def  f1():
	global  a
	a = 20
	print(a) #20 
	print(globals()['a']) # 20
	a = 30
# End of the function
a = 10
print(a) # 10
f1()
print(a)  # 20