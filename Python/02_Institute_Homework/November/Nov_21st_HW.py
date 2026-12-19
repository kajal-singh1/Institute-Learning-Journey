#1
'''
Modify  following   program  with  walrus  operator
Hint:  Combine  lines  6  and   8  to a  single  line  with   walrus  operator
# '''
# sum =  ctr = 0
# while  x := eval(input('Enter input  (ctrl + z  to  stop)  :  '))  :
# 	try:
# 		sum += x 
# 		ctr +=1  
# 	except  EOFError:
# 		try:
# 			print('Average : ' , sum / ctr)  
# 			exit()
# 		except  ZeroDivisionError:
# 			print('Enter  at  least  one  input')
	# except  NameError , TypeError:
	# 	print('Input  cannot  be  string')

#2
# return  statement  demo  program
# def  f1():
# 	print('f1  function')
# 	return  25  
# 	print('Hello') 
# # End  of  the  function
# print('Begin')
# x =  f1() 
# print(x) 
# print('End')   

#3
# Find outputs  (Home  work)
# def   f1():
# 	print('Hyd')
# 	print('Sec')
# 	print('Cyb')
# # End  of  the  function
# print('Begin') 
# x = f1()  
# print(x) 
# print(type(x))  
# print('End')

#5
# Find  outputs  (Home  work)
# def  f1():
# 	return   10 , 20 , 30
# # End  of  the  function
# x = f1()
# print(x)
# print(type(x))
# a , b , c =  f1()   
# print(a)
# print(b)
# print(c)
# print('for  loop')
# for  x   in   f1():
# 	print(x)

#6
# Find  outputs
# def    f1():
# 	return  10
# 	return  20
# 	return  30
# # End  of  the  function
# print('Begin')
# x = f1()  
# print(x)
# print('End')
# return   100

#7
# Find  outputs
# f1() 
# def   f1():
#         print('Hello')
# print(f1())  
# print(f1)

#8
# Find  outputs  (Home  work)
# print('Hello')
# def  f1():
#         print('f1  function')
# # End  of  the  function
# print('Hi')
# print(f1())
# print(f1)
# print('Bye')

#9
#  Find  outputs
# def    f1():
#         print('Hyd')
#         print('Sec')
#         print('Cyb')
# # End  of  the  function
# print('Begin')
# print(type(f1))
# print(id(f1))
# print('End')

#10
# This  is  not  a  home  work
# Can  function  of  a  program  be  called  from  a  different  program ?
# def  f1():
# 	print('Function  of  prog7a')



'''
py  prog7a.py
What  are  the  outputs ?  ---> No  outputs  becoz  function  f1()  is  not  called
'''

#11
# Find  outputs
# import Nov_20th_HW 
# def   f1():
# 	print('Function  of  prog7b')

#12
# Nov_20th_HW.f1()
# print(f1())
# How  to  call  function  f1()   of  prog7a
# How  to  call  function  f1()   of  prog7b (i.e. current  program)

#13
# Find  outputs
# How  to  import  function  f1()  from  prog7a 
# import Nov_20th_HW
# def   f1():
# 	print('Function  of  prog7c')
# Nov_20th_HW.f1()
# f1()
# How  to  call  function  f1()   of  prog7a
# How  to  call  function  f1()   of  prog7c (i.e. current  program)
# prog7a . f1()

#14
# Find  outputs
# def  f1():
# 		print('f1  Function')
# 		f2()
# # f1.f2()		
# def  f2():
# 		print('f2  function')
# f1()

#15
#  Find  outputs (Home  work)
# def   add(a , b):
#         return  a + b
# #End  of  the  function
# print(add(10 , 20))  #  30
# print(add('Hyder' , 'abad')) # Hyderabad
# print(add(10.8 , 20.6)) # 31.4
# print(add(True , False)) # 1
# print(add(3 + 4j , 5 + 6j)) # 8 + 10j
# print(add(25 , 10.8)) # 35.8
# print(add([25 , 10.8 , 'Hyd'] , [True , None , 3+4j , 'Sec'])) # concatinates
# print(add(10 , '20')) # Error

#16
# Modify  following  program  such  that  every  function  should  be  executed
# def  f1():
# 	print('No-argument  function')
# f1()

#17
# def  f1(x):
# 	print('Single  argument  function  : ' , x)
# f1(1)

# def  f1(x , y):
# 	print('Two  argument  function : ' , x , y)
# f1(1,2)

# def  f1(x , y , z):
# 	print('Three  argument  function : ' , x , y , z)
# f1(1,2,3)

# Find  outputs  (Home  work)
# def   disp(empno , ename , sal):
#         print(F'Emp  Number  :  {empno} \t  Emp Name  :  {ename} \t  Salary  :  {sal}')
# # End  of  the  function
# disp(25 , 'Rama  Rao' , 10000.0)
# disp('Sita' , 20000.0 , 35)

#18
# def   f1(a,b):
# 	return a,b
# 	# write  logic
# x = f1(1,2)
# # Read  inputs
# print(x)
# Call  the  function
# print  the  results

#19
'''
Write   a  function  to  test  a  number  is  prime  (or)  not.
1) What  is  a  prime  number ?  --->  A  number  without  divisors  except  1  and  itself

2) Let  input  be  25
    What  is  the  range  of  divisors ? --->  i = 2 , 3 , 4 , 5 , 6 , .... 12

3) Let  input   be  11
    What  is   the  range  of  divisors ? ---> i = 2 , 3 , 4 , 5 

4) What  should  be  done  when  'i'  is  not  a  divisor  of  input  number ?  ---> Move  to  the  next  element  of  range  object

5) What  should  be  done  if  'i'  is  a  divisor  of  input  number ?  --->  return   False

6) What  should  be  done  if  there  are  no  divisiors  to  input  number  ? --->  return  True  outside  the  loop
'''

# 1) prime(25)  --->  
#     How  many  times  is  for  loop  executed ?  --->  

# 2) prime(11) --->  
#     How  many  times  is  for  loop  executed ?  ---> 

# 3) prime(2) ---> 
#     How  many  times  is  for  loop  executed ?  ---> 

# 4) prime(49) --->  
#     How  many  times  is  for  loop  executed ?  --->
# How  to  read  an  integer  number

def  is_prime(n):
    for i in range(2, n//2):
        if n % i == 0: 
            return False
    return True
	# return  True  when  'n'  is  prime  number  and  False  otherwise
     
# n = int(input("Enter the number: "))
# if  n < 2:
#     print('Invalid  input')
# elif  is_prime(n):
#     print('Prime  number')
# else:
#     print('Composite  number')
