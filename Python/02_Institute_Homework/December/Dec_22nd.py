'''
Repeat  prog5a  such  that  methods  are  called  in  a  different  way

1) What  are  the  two  ways  to  call  a  method ?  --->  object . method()  and  classname . method(object)

2) Import  triangle  class  defined  in  prog5a  but  do  not  define  triangle  class  again
'''
# How  to  create  triangle  object
# How  to  call  get()  method  in  another  way
# How  to  call  test()  method  in  another  way
# print('Area : ',  How  to  call  area()  method  in  another  way)
# print('Perimeter: ',  How  to  call  peri()  method  in  another  way)
# from Dec_21st import triangle

# t1 = triangle()
# # classname . method(object)
# triangle.get(t1)
# triangle.test(t1)
# print('Area: ', triangle.area(t1))
# print('Perimeter: ', triangle.peri(t1))

#2
#  Find  outputs  (Home  work)
# class   c1:
# 	def  m1(self):
# 		x = 10
# 		self . x = 20
# 		print(x) # 10
# 		print(self . x) # 20
# 		x += 5
# 		self . x += 7
# 	def   m2(self):
# 		# print(x) # name 'x' is not defined
# 		print(self . x) # 27
# 		self . x += 6
# # End  of  the  class
# a = c1()
# a . m1()
# a . m2()
# print(a . x) # 33
# print(self . x) # name self is not defined
# print(x) # name 'x' is nor defined


#3
'''  (Home  work)
Write  a  program  to  add  two  objects  where  each  object  has  three  values  and
store  results  in  third  object

1st  object   --->  x = 10 , y = 20 , z = 30

2nd  object --->  x = 40 , y = 50 , z = 60

3rd  object  --->  x = 10 + 40 = 50 , y = 20 + 50 = 70 , z = 30 + 60 = 90
'''
# class  Test:
# 	def   get(self):
# 		 How  to  read  inputs  into  variables  x , y  and  z  
# 	def   add(self , m , n):
# 		 How  to  add  objects  m  and  n  and  store  results  in  object 
# 	def  disp(self):
# 		 How  to  print  object  
# # End  of  the  class
# How  to  create  three  Test  class  objects  a , b  and  c
# print('First  Object')
# How  to  read  inputs  into  object  'a'
# print('Second  Object')
# How  to  read  inputs  into  object  'b'
# How  to  add  objects  a  and  b  and  store  results in  object  'c'
# print('Addition  results')
# How  to  print  object  'c'
# class Test:
#     def get(self):
#         self.x = int(input("Enter 1st number: "))
#         self.y = int(input("Enter 2nd number: "))
#         self.z = int(input("Enter 3rd number: "))

#     def add(self, m, n):
#         self.x = m.x + n.x
#         self.y = m.y + n.y
#         self.z = m.z + n.z

#     def disp(self):
#         print("x: ",self.x)
#         print("y: ", self.y)
#         print("z: ", self.z)

# a = Test()
# b = Test()
# c = Test()

# print("First Object: ")
# a.get()
# print('Second Object: ')
# b.get()
# c.add(a,b)
# print("Addition Results: ")
# c.disp()

        
#4
# Find  outputs  (Home  work)
class   c1:
	def   m1(self):
		print(id(self)) # prints address wrt a . m1() , prints address wrt b . m1() , prints address wrt c.m1()
# End  of  the  class
a = c1()   
print(id(a)) # prints address
a . m1()  
b = c1()  
print(id(b)) # prints address
b . m1()  
c = c1()  
print(id(c)) # prints address
c . m1()