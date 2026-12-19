#
# nums = [1,2,3,1]
# counts = {}

# for i in nums:
#     if i in counts:
#         counts[i] += 1
#     else:
#         counts[i] = 1

# for k,v in counts.items():
#     if v > 1:
#         print("Duplicates")

#1
# Find  outputs  (Home  work)
# def    f1(a , b , c):
#           print(F'a  :  {a}    \t  b  :  {b}  \t  c :  {c}')
# End  of  the  function
# f1(a = 10 , b = 20 , c = 30) # a:{10} b:{20} c:{30}
# f1(25 , 10.8 , 'Hyd') # a:{25} b:{10.8} c:{Hyd}
# f1(b = 40.7 , a = 50.2 , c = 60.5) # a:{50.2} b:{40.7} c:{60.5}
# f1(c = 'Hyd' , b = 'Sec' , a = 'Cyb') #a  Cyb   b : Sec  c :  Hyd
# f1(c = 3 + 4j , a = True , b = None) # a:True  b : None  c:(3+4j)
# f1(25 , c = 10.8 , b = 'Hyd') # 25, hyd 10.8
# f1(a = 100 , 200 , 300) # Error
# f1(True , None , b = 'Hyd') # Error
# f1(10 , 20 , x = 30) # Error
# f1(10 , 20)# Error

#2
# Find  outputs (Home  work)
# def    disp(empno , ename , sal):
#         print(F'Emp  Number : {empno:4}  \t  Emp  Name : {ename:15}  \t  Salary : {sal}')
# # End  of  the  function
# disp(25 , 'Rama Rao' , 10000.0) #Emp  Number :   25    Emp  Name : Rama Rao    Salary : 10000.0
# disp(ename = 'Sita' , sal = 20000.0 , empno = 35) # Emp  Number :   35        Emp  Name : Sita                Salary : 20000.0
# x = 'Rama  Rao'
# y = 30000.0
# z = 20
# disp(x , y , z) # Emp  Number : Rama  Rao   Emp  Name : 30000.0     Salary : 20

#3
#  Tricky  program
# Find  outputs (Home  work)
# def    f1(a , b , c):
# 	return  a + b * c
# #end  of  the  function
# print(f1(3 , 4 , 5)) # 23
# print(f1(*[6 , 7 , 8])) # 62 
# # print(f1([6 , 7 , 8])) # Error
# print(f1(*{1 : 2 , 3 : 4 , 5 : 6})) # 16(keys multiplicaion)
# print(f1(**{'c' : 2 , 'b' :  4 , 'a' : 6})) # 14 as KA
# # print(f1({'c' : 2 , 'b' :  4 , 'a' : 6})) # Error
# print({**{'c' : 2 , 'b' :  4 , 'a' : 6}}) # 
# # print(f1(**{'c' : 2 , 'a' : 4 , 'x' : 6})) # Error bcoz of x
# print(**{'c' : 2 , 'b' :  4 , 'a' : 6}) # error due to keys

#4
# Identify  Error (Home  work)
# a = [10 , 20 , 15 , 5 , 12]
# print(25 , 10.8 , 'Hyd' , separator = '\t') # ivlaid kw
# print(25 , 10.8 , 'Hyd' , endofline = '\t') # invalid keyywrd
# print(25 ,  sep = '\t' , 10.8 , end = '\t' , 'Hyd') # PA's are followed ky KA's

#5
# Keyword  only   arguments  demo  program
# def   f1(* , a , b):
#         print(F'a  :  {a}  \t  b :  {b}')
# End  of  the  function
# f1(a = 10 , b = 20) # a  :  10          b :  20
# f1(b = 30 , a = 40) # a  :  40          b :  30
# f1(50 , 60) # only KA's
# f1(70 , b = 80) # only KA's
# f1(a = 15 , 25) # only KA's

#6
#Find  outputs (Home  work)
# def  f1(a , * , b , c):
#         print(F'a  :  {a}  \t  b :  {b}  \t  c  :  {c} ')
# # End  of  function
# f1(10 , b = 20 , c = 30) # a  :  10          b :  20         c  :  30 
# f1(a = 40 , b = 50 , c = 60) # a  :  40          b :  50         c  :  60 
# f1(c = 100 , b = 90 , a = 80) # a  :  80          b :  90         c  :  100 
# f1(70 , 80 , c = 90) # Error only one PA
# f1(70 , 80 , 90) # Error
# f1(c = 15 , b = 25 , 35)

#7
# Identify error (Home  work)
# def   f1(a  , b , *): #atleatone element after star need to be there
#         pass

#8
# Positional  only  arguments  demo  program
# def   f1(a , b , /):
#         print(F'a  :  {a}  \t  b  :  {b}')
# End  of   the  function
# f1(10 , 20) # a  :  10          b  :  20
# f1(a = 30 ,  b = 40) # Error only PA's allowed
# f1(50 , b = 60) # Error only PA's allowed
# f1(a = 70 , 80) # first PA then KA

#9
# Find  outputs (Home  work)
# def  f1(a , b , / , c):
#         print(F'a  :  {a}  \t  b :  {b}  \t  c  :  {c} ')
# # End  of  function
# f1(10 , 20 , 30) #a  :  10          b :  20         c  :  30 
# f1(40 , 50 , c = 60) # a  :  40          b :  50         c  :  60
# f1(a = 70 , b = 80 , c = 90) # error
# f1(a = 100 , b = 110 , 120) # first PA's then KA's
# f1(a = 130 , 140 , c = 150) # first PA's then KA's
# f1(160 , b = 170 , 180) # first PA's then KA's
# f1(190 , b = 200 , c = 210) # error only 2 PA's where allowed

#10
# Find outputs(Home  work)
# def  f1(a , b , / , c , d , * , e  , f):
#         print(F'a  :  {a}  \t  b  :  {b}  \t  c  :  {c}  \t  d  :  {d}  \t  e  :  {e}  \t  f  :  {f}')
# End of the function
# f1(10 , 20 , 30 , d = 40 , e = 50 , f = 60) #a  :  10          b  :  20        c  :  30        d  :  40        e  :  50           f  :  60
# f1(1 , b = 2 , c = 3 , d = 4 , e = 5 , f = 6) # only 2 pa's
# f1(1 , 2 , 3 , 4 , 5 , f = 6) # only 1 ka
# f1(10 , 20 , c = 30 , 40 , e = 50 , f = 60) #1st PA's
# f1(10 , 20 , 30 , 40 , e = 50 , f = 60) # a  :  10          b  :  20        c  :  30        d  :  40        e  :  50           f  :  60

#11
# Identify error (Home  work)
# def  f1(/ , a , b ,  c): #atleast one argument before /
#         pass
# def   f2(a , b , c , *): #atleast one argument after *
#         pass

#12
# Identify  error  (Home  work)
# def  f4(* , a , b , c , /): # a,b,c are KA's now they cant be PA's
# 	        pass

#13
# Find  outputs  (Home  work)
# def  f1(x):
# 	print('1st  function : ' , x)
# def  f1(y):
# 	print('2nd  function : ' , y)
# def  f1(z):
# 	print('3rd  function : ' , z)
# f1(z = 10) #3rd  function :  10
# f1(y = 20)
# f1(x = 30)

#14
# Default  arguments  demo  program
# def   add(a  , b = 20 , c = 30):
#         return   a + b + c
# #end  of  the  functiom
# print(add(100)) # 150
# print(add(100 , 200)) # 330
# print(add(100 , 200 , 300)) # 600
# print(add(100 , c = 200)) # 320
# print(add(c = 100 , b = 200 , a = 300)) # 600
# print(add(c = 100 , a = 200)) # 320
# print(add()) # Error
# print(add(a = 100 , 200)) # Error
# print(add(100 ,  , 300)) # Error
# print(add(100 ,  b , 300))  # Error

#15
# Identify  Error
# def   f1(a = 10 ,  b ,  c = 20 ,  d):  # error
# 	pass
# def   f2(b , d , a = 10 , c = 20): 
# 	pass

#16
#  Find  outputs (Home  work)
# def   f1(a = 10):
#         print(a)
# # End  of  the  function
# f1(20)
# f1()
# f1(a = 30)

#17
# Find  outputs (Home  work)
# def  add(a , b , c = 10 , d = 20):
#         return  a + b + c + d
# End  of  the  function
# print(add(100 , 200)) # 330
# print(add(100 , 200 , 300)) # 620
# print(add(100 , 200 , 300 , 400)) # 1000
# print(add(b = 100 , a = 200)) # 330
# print(add(100 , 200 , d = 300)) # 610
# print(add(d = 100 , a = 200 , b = 300)) # 610
# print(add(c = 100 , d = 200 , 300 , 400)) # first PA
# print(add(100 , 200 , c = 300 , x = 400)) # error 
# print(add()) # error

#18
#  Find  outputs (Home  work)
# def    f1(x = 25):
#         return  x
# def   f2(x):
#         return  x
# # End  of  the  function
# print(f1(10)) # 10
# print(f1()) # 25
# print(f2(20)) # 20
# print(f2()) # Error

#19
# Find  outputs (Home  work)
# def   disp(ch = '*' , n = 4):
#         print(ch *  n)
# # End of the function
# disp('-' , 6) # ------
# disp('$') # $$$$
# disp() # ****
# disp(n = 5) # *****
# disp(5) # 
# disp(n = 7 , ch = '%') # %%%%%%%
# disp(7 , '@') # @@@@@@@
# disp(7 , n = 6) # 42
# disp(ch = '!' ,  5) # 1st PA

#20
# Find  outputs (Home  work)
# def  power(a , b  =  2):
#         return  a ** b
# # End  of the function
# print(power(2 , 6)) # 64
# print(power(5)) # 25
# print(power(b = 3 , a = 4.5)) # 91.125
# print(power(3 + 4j)) # (-7+24j)
# print(power(True)) # 1
# def   power(b = 2 , a):
#  	 pass

#21
# Find outputs  (Home  work)
# def   add(a , b):
# 	print('2-argument  function')
# 	return a + b
# def  add(a , b , c):
# 	print('3-argument  function')
# 	return a + b + c
# def  add(a  = 1 , b  = 2 , c   = 3 , d = 4):
# 	print('4-argument  function')
# 	return a + b  + c + d
# # End  of  the  function
# print(add(10 , 20 , 30 , 40)) # 100
# print(add(50 , 60 , 70)) # 184
# print(add(80 , 90)) # 177
# print(add(100)) # 109
# print(add()) # 10

#23
# Find outputs  (Home  work)
# def  disp(a , b):
#         print('2-argument function  :  ' , a , b)
# def  disp(a , b , c , d):
#         print('4-argument  function  :  ' , a , b , c , d)
# def disp(a , b , c = 25):
#         print('3-argument  function  :  ' , a , b , c)
# # End  of  the  function
# disp(10 , 20 , 30) # 10 20 30
# # disp(40 , 50 , 60 , 70) # error
# disp(80 , 90) # 80 90 25

#24
# Find  outputs(Home  work)
# def  add(a = 10 , b , c):
#         pass
# def  add( * , a = 10 , b , c ):
#         return  a + b + c
# # End  of  the  function
# print(add(a = 30 , b = 40 , c = 50)) # 120
# print(add(b = 60 , c = 70)) # 120 
# print(add(c = 80 , b = 90 , a = 100)) # 120
# print(add(c = 25 , a = 43)) # error 
# print(add(1 , 2 , 3)) # error
# def  add(a , b = 10 ,  c ,  * , d  , e = 20 , f):
# 		pass

#25
# Find  outputs
# def  f1(a , b , c = 25 , d = 'Hyd' , e = [10 , 20 , 30] , f = (40 , 50 , 60)):
#         pass
# def   f2(x , y , z):
# 	pass
# def   f3(x , y , z = 10.8):
# 	pass
# #End of the function
# print(f1 . __defaults__) # (25, 'Hyd', [10, 20, 30], (40, 50, 60))
# print(type(f1 . __defaults__)) # <class 'tuple'>
# print(f2 . __defaults__) # None
# print(type(f2 . __defaults__)) # <class 'NoneType'>
# print(f3 . __defaults__) # (10.8,)

#26
# Find  output (Home  work)
def   f1(a = []):
        pass
print(f1 . __defaults__) # ([],)