# #1
# # What  are  the  outputs  if  inputs  are  25 , Rama  Rao ,  male , 52 , 48 , 55   (Home  work)
# from  Dec_23rd  import  Student
# s = Student() # initializes empty object
# print(s . __dict__) # {}
# s . get()
# print(s . __dict__) # {'rno': 23, 'sname': 'kjl', 'gender': 'f', 'm': [45, 45, 67]}
# s . compute()
# print(s . __dict__) # {'rno': 23, 'sname': 'kjl', 'gender': 'f', 'm': [45, 45, 67], 'tot': 157, 'avg': 52.333333333333336, 'grade': 'Second Class'}

#2
'''
Repeat  student  program  for  'n'  students

1) import  student  class  defined in  prog9a  but  do  not  rewrite

2) Use  list  of  objects
'''
# from  prog9a  import  student
# How  to  read  number  of  students  into   variable  'n'
# How  to  store  'n'  student  class  objects   in  list  'a'
# How  to   read  each  student  data  into   the  object  held  by  the  list
# How  to   store  results  in   each  object  held  by  the  list
# How  to   print  each  object  held  by  the  list
# from  Dec_23rd  import  Student

# n = int(input("How many students?: "))

# a =[]
# for i in range(n):
#     a.append(Student())

# for i in range(n):
#     print('Student: ', i+1)
#     a[i].get()

# for i in range(n):
#     a[i].compute()

# for i in range(n):
#     a[i].disp()

#2
'''
Write  a  program  to  add , subtract , multiply  and  divide  two  rational  numbers

1) 1st  rational  number  --->  2 / 3
    2nd  rational  number  --->   5 / 9
    What  is  the  sum  ?  --->  2 / 3 + 5 / 9 =  (18 + 15) / 27 = 33 / 27 = 11 / 9
    What  is  the  difference  ?  ---> 2 / 3 - 5 / 9 = (18 - 15) / 27 = 3 / 27 = 1 / 9
    What  is  the  product  ?  ---> 2 / 3 * 5 / 9 = 10 / 27  = 10 / 27
    What  is   the  division  ?  ---> 2 / 3 /  5 / 9 = 2 / 3 * 9 / 5 = 18 / 15 = 6 / 5  --->  Succesful  division

2) 1st  rational  number  --->  2 / 3
    2nd  rational  number  --->   0 / 9
    What  is  the  sum  ?  ---> 2 / 3 + 0 / 9 = (18 + 0) / 27 = 18 / 27 = 2 / 3
    What  is  the  difference  ?  ---> 2 / 3 - 0 / 9 = (18 - 0) / 27 = 18 / 27 = 2 / 3
    What  is  the  product  ?  ---> 2 / 3 * 0 / 9 = 0 / 27  =  0 /  27  ---> 
															Simplification  is  not  needed  becoz  numerator  is  0
    What  is   the  division  ?  ---> 2 / 3 /  0 / 9 = 2 / 3 * 9 / 0 = 18 / 0  ---> Division  is  not   permitted

3) When  is  simplification  needed ?  ---> When  numerator  is  non-zero
'''
# import  math
# class  Rat:
# 	def  get(self):
# 		How  to  read  numerator  
# 		How  to  read  denominator 
# 		How  to  call  test()  method
# 	def  test(self):
# 		Ask  user  to  reenter  denom  when  denom  is  zero
# 	def    __str__(self):
# 			 return  values  of  object  in  the  form  of  rational  number  such   as  '2 / 3'
# 	def   add(self , a , b):
# 		How  to  add  objects  'a'  and  'b' and  store  results  in  object  
# 		How  to  simplify  object  
# 	'''
# 	c . add(a , b)
# 	object  a  --->  2 / 3
# 	object  b  --->  5 / 9
# 	object  c  --->  2 / 3 + 5 / 9 = (2 * 9 + 5 * 3) / (5 * 9) = 33 / 27 = 11 / 9
# 	'''
# 	def   sub(self , a , b):
# 		How  to  subtract  objects  'a'  and  'b' and  store  results  in  object 
# 		How  to  simplify  object  
# 	'''
# 	d . sub(a , b)
# 	object  a  --->  2 / 3
# 	object  b  --->  5 / 9
# 	object  d  --->  2 / 3 - 5 / 9 = (2 * 9 - 5 * 3) / (5 * 9) = 3 / 27 = 1 / 9
# 	'''
# 	def   mul(self , a , b):
# 		How  to  multiply  objects  'a'  and  'b' and  store  results  in  object  
# 		How  to  simplify  object 
# 	'''
# 	e . mul(a , b)
# 	object  a  --->  2 / 3
# 	object  b  --->  5 / 9
# 	object  e  --->  2 / 3 * 5 / 9 = (2 * 5) / (3 * 9) = 10 / 27
# 	'''
# 	def    div(self , a , b):
# 		How  to  divide  objects  'a'  and  'b' and  store  results  in  object  
# 		How  to  simplify  object 
# 	'''
# 	f . div(a , b)
# 	object  a  --->  2 / 3
# 	object  b  --->  5 / 9
# 	object  f  --->  2 / 3 / 5 / 9 = 2 / 3 * 9 / 5 = (2 * 9) / (3 * 5) = 18 / 15 = 6 / 5
# 	'''
# 	def   simplify(self):
# 			How  to  find  gcd  of  numerator  and   denominator
# 			How  to  simplify  rational  number  in  object  self  i.e.  12 / 15  should  be  simplified  to  4 / 5
# 	'''
# 	c . simplify()
# 	1)  12 / 15  --->  4 / 5
# 	2) 10 / 27   --->  10 / 27
# 	3) 0 / 27  --->   0 / 27
# 	'''
# # End  of the class
# How  to  create  6  objects  a , b , c , d , e , f
# How  to  read  rational  number  into  object  'a'
# How to  read  rational  number  into  object  'b'
# How  to  add  rational  numbers  in  objects  a  and  b  and  store  results  in  object  'c'
# How  to  subtract  rational  numbers  in  objects  a  and  b  and  store  results  in  object  'd'
# How  to multiply  rational  numbers  in  objects  a  and  b  and  store  results  in  object  'e'
# How  to  divide  rational  numbers  in  objects  a  and  b  and  store  results  in  object  'f'
# How  to  print  object   'c'
# How  to  print  object   'd'
# How  to  print  object   'e'
# if  ???
# 	How  to  print  object  'f
# else:
# 	print('Division  is  not  permitted')


# '''
# Object  'a'  --->  

# Object  'b'  --->  

# Object  'c'  --->  

# Object  'd'  --->  

# Object  'e'  --->  

# Object  'f'  --->  
# '''
# import math
# class Rational:
#     def get(self):
#         self.n = int(input("Enter Numerator: "))
#         self.d = int(input("Enter Denominator: "))
#         self.test()

#     def test(self):
#         while self.d == 0:
#             print("Denominator can't be zero")
#             self.d = int(input("Re-enter Denominator: "))

#     def __str__(self):
#         return f"{self.n}/{self.d}"

#     def add(self,a,b):
#         self.n = (a.n * b.d) + (b.n * a.d)
#         self.d = a.d * b.d
#         self.simplify()
        
#     def sub(self, a, b):
#         self.n = (a.n * b.n) - (b.n * a.d)
#         self.d = a.d * b.d
#         self.simplify()

#     def mul(self, a, b):
#         self.n = (a.n ) * (b.n)
#         self.d = a.d * b.d
#         self.simplify()

#     def div(self, a, b):
#         self.n = (a.n * b.d) 
#         self.d = a.d * b.d
#         self.simplify()
       
#     def simplify(self):
#         g = math.gcd(self.n, self.d)
#         self.num = self.n // g
#         self.den = self.d // g

# a = Rational()
# b = Rational()
# c = Rational()
# d = Rational()
# e = Rational()
# f = Rational()
    
# print("Enter 1st Rational Number: ")
# a.get()

# print("Enter 2nd Rational Number: ")
# b.get()

# c.add(a, b)
# d.sub(a, b)
# e.mul(a, b)

# print("Object a:", a)
# print("Object b:", b)
# print("Object c:", c)
# print("Object d:", d)
# print("Object e:", e)

# if b.n != 0:
#     f.div(a, b)
#     print("Object f:", f)
# else:
#     print("Division is not permitted")


#3
#  Find  outputs  (Home  work)
class   rat:
	def    m1():
		pass
# End  of  the  class
# a = rat()
# a . nr = 22
# print(hasattr(a , 'nr')) # True
# print(hasattr(a , 'dr')) # False
# print(hasattr(a , 'm1')) # True
# print(hasattr(a , 'm2')) # False
# print(hasattr(rat , 'm1')) # True
# print(hasattr(rat , 'm2')) # False
# print(hasattr(rat , 'nr')) # False

# Object  'a'  ---> nr = 22

#4
# Find  outputs  (Home  work)
# class  Cat:
# 	def  talk(self):
# 		print('Meow Meow Meow ....') # Meow Meow Meow ....
# class  Dog:
# 	def  bark(self):
# 		print('Bhow Bhow Bhow ....') # Bhow Bhow Bhow ....
# class  Goat:
# 	def  talk(self):
# 		print('Mehar  Mehar  Mehar  ....') # Mehar  Mehar  Mehar  ....
# #end of the class
# a = [Cat() , Dog() , Goat()]
# for  x  in   a:
# 	if   hasattr(x , 'talk'):
# 		x . talk()
# 	else:
# 		x . bark()


#5
#  Find  outputs  (Home  work)
# class    c1:
#         pass
# # End of the class
# a = c1()
# a . x = 10
# varname = input('Enter  variable  name  to  be  added  to  object  :  ')   #  Assume  that  input  is  'y'
# value = eval(input('Enter  value  of  the  variable  :  '))   #  Assume  that  input  is   20
# setattr(a , varname , value)
# print(a . __dict__)
# print(a . x) # 10
# while  True:
# 	try:
# 		varname = input('Enter  variable  name  whose  value  is  to  be  retrieved  :  ')
# 									#  Assume  that  input  is  x  in  1st   iteration  ,  y  in   2nd   iteration  and  z  in  3rd  iteration
# 		print(getattr(a , varname))
# 	except:
# 		print(F'Invalid  variable   name   :  {varname}')
# 		break

#  Object   'a'   ---> x = 10,  y = 20 

'''
(Home  work)
Write  a  program  to  convert  a  dictionary  {'Empno' : 25 , 'Ename' : 'Rama  Rao' , 'Sal' : 10000.0}
to  Emp  class  object
i.e.  object  should  contain  empno = 25 , ename = 'Rama  Rao' , Sal = 10000.0

Hint:  Use  setattr()  and  getattr()  functions
'''
# class  Emp:
#         pass
# #End  of  the  class
# dict = {'Empno' : 25 , 'Ename' : 'Rama  Rao' , 'Sal' : 10000.0}
# How  to  convert  dictionary  to  object  'e'  with  for  loop
# How  to  print  object  'e'  with  for  loop
class Emp:
	pass
e = Emp()
dict = {'Empno' : 25 , 'Ename' : 'Rama  Rao' , 'Sal' : 10000.0}
for x,y in dict.items():
	setattr(e, x, y)

for x in dict:
	print(f"{x} = {getattr(e, x)}")
	