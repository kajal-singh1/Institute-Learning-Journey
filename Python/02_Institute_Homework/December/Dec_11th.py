#1
# Find  outputs   (Home  work)
# a = 25 , 10.8 , 3 + 4j , 'Hyd' , True , None , 'Hyd' , 25
# print(a) # 25 , 10.8 , 3 + 4j , 'Hyd' , True , None , 'Hyd' , 25
# print(type(a)) # class tuple
# a[3] = 'Sec' # Error
# a[3 : 6] = 60 , 70 , 80 # Error


#2
# What   are  the  outputs  if  input  is  (10 , 20 , 30 , 40) ?   (Home  work)
# a = input('Enter  Tuple  :  ') #  (10 , 20 , 30 , 40)
# print(a) #  (10 , 20 , 30 , 40)
# print(type(a)) # class str
# b = eval(a) #
# print(b)  #(10 , 20 , 30 , 40)
# print(type(b)) # class tuple
# print(len(b)) # 4


#3
# Find  outputs  (Home  work)
# a = (10 , [20 , 30 , 40] , 50 , 60) 
# a[1][0] = 70 
# print(a) # (10, [70, 30, 40], 50, 60)
# a[1] = [80 , 90] # error 
# print(a)


#4
# Find  outputs  (Home  work)
# a = [10 , (20 , 30 , 40) , 50 , 60]
# # a[1][0] = 70 # Error
# print(a)
# a[1] = [80 , 90]
# print(a) # [10, [80, 90], 50, 60]


#5
# Find  outputs   (Home  work)
# a = 25
# b = 10.8
# c = 'Hyd'
# d = True
# x = a , b , c , d
# print(x) # (25, 10.8, 'Hyd', True)
# print(type(x)) # class tuple


#6
# Find  outputs   (Home  work)
# x = 25 , 10.8 , 'Hyd' , True
# a , b , c , d = x  
# print(a) # 25
# print(b) # 10.8
# print(c) # 'Hyd'
# print(d) # True
# p , q , r =  x  # Error
# a , b , c , d  , e = x # Error


#7
# Find  outputs   (Home  work)
# x = 25 , 10.8 , 'Hyd' , True
# a , *b , c = x
# print(a) # 25
# print(b) # [10.8,'Hyd']
# print(c) # True


#8
# Find  outputs   (Home  work)
# tpl = 25 , 10.8 , 'Hyd' , True
# a , b , *c , d , e = tpl
# print(a) # 25
# print(b) # 10.8
# print(c) # []
# print(d) # 'Hyd'
# print(e) # True


#9
# Find  outputs   (Home  work)
# x = 25 , 10.8 , 'Hyd' , True , 3 + 4j
# a , b , _ , d , _= x
# print(a) # 25
# print(b) # 10.8
# print(_) # (3+4j)
# print(d) # True
# print(_) # (3+4j)


#10
# tuple()  function  demo  program   (Home  work)
# a = range(100 , 150 , 10)
# b = tuple(a) 
# print(b) # (100, 110, 120, 130, 140)
# print(type(b)) # class tuple
# c = [10 , 20 , 15, 18]
# d = tuple(c) 
# print(d) # (10 , 20 , 15, 18)
# e = tuple('Vamsi')
# print(e) # ('V', 'a', 'm', 's', 'i')
# # print(tuple(25)) # Error
# print(tuple()) # ()

'''
tuple()  function
--------------------
1) What  does  tuple(sequence)  do  ?  ---> Converts  sequence  to  tuple

2) What  does  tuple(No-args)  do  ?  ---> Returns  an  empty  tuple

3) Is  tuple(non-sequence)  valid ?  ---> No  becoz  tuple()  function  expects  sequence  but  non-sequence  is  passed

4) How  many  arguments  can  tuple()  function  have ?  ---> 1 (or)  none  but  not  more  than  one
'''


#11
# index()  and  count()  methods  demo  program   (Home  work)
# a = (10 , 20 , 15 , 12 , 14 , 15 , 18 , 19 , 15 , 12 , 25)
#  0    1      2     3    4     5     6    7     8    9    10
# How  to  print  index  of  each  15  in  tuple  'a'  and  also  print  number  of  times  15  is  in  the  tuple
# pos = -1
# for i in range(a.count(15)):
#     pos = a.index(15, pos+1)
#     print(pos)

# print(a.count(15))


#12
#  How  to  modify  an  element  of  tuple ?    (Home  work)
# a  =  10 ,  20 ,  30 ,   40 ,  50
#     0      1       2       3      4
# a[2] = 35 #error
# print(a)
# print(id(a))
# How  to  modify  30  in  tuple  to  35
# a = a[:2] + (35,) + a[3:]
# print(a)
# print(id(a))


#13
# How  to  delete  an  element  of  tuple ?   (Home  work)
# a  = 10 , 20 , 30 , 40 , 50
#    0     1      2     3      4
# a . remove(30) # Error
# del  a[2] # Error
# a . pop(2) # Error
# print(a)
# print(id(a))
# How  to  remove  30  from  tuple  'a'
# a = a[:2] + a[3:]
# print(a)
# print(id(a))


#14
# Tuple  Comprehension
# g = (x * x   for   x   in   range(5)) 
# print(type(g)) # generator 
# print(g)  
# print(*g) # 0 1 4 9 16
# t = tuple(x * x   for   x   in   range(5)) 
# print(t) #(0, 1, 4, 9, 16)
# print(type(t)) # class tuple


#15
#  Nested   tuple  (Home  work)
# a = ( (10 , 20)  ,  (30 , 40 , 50)  ,  (60 , 70 , 80 , 90) )
# print(a) # ( (10 , 20)  ,  (30 , 40 , 50)  ,  (60 , 70 , 80 , 90) )
# print(type(a)) # class tuple
# print(len(a)) # 3
# print(How  to  print  1st  inner  tuple)
# print(a[0])
# print(How  to  print  2nd  inner  tuple)
# print(How  to  print  3rd  inner  tuple)
# print(a[1])
# print(a[2])
# print(How  to  print  20)
# print(How  to  print  50)
# print(How  to  print  90)
# print(a[0][1])
# print(a[1][2])
# print(a[2][3])


#16
# Find  outputs  (Home  work)
# a = ((10 , 20 , 30),)
# print(How  to   print  inner  tuple)
# print(How  to   print  inner  tuple  in  another  way)
# print(How   to  print   10)
# print(How   to  print   20)
# print(How   to  print   30)
# print(a[0])
# print(*a)
# for x in a[0]:
#     print(x)
# b = ((),)
# print(How  to   print  inner  tuple  of  tuple  'b')
# print(How  to   print  inner  tuple  of  tuple  'b'  in  another  way)
# print(b[0])
# print(*b)


#17
#  Find  outputs (Home  work)
# a = ((10 , 20 , 30))
# print(a) # (10,20,30)
# print(*a) #  10, 20, 30
# b = (()) 
# print(b) # ()
# print(*b) # empty space


#18
# What  are  the  outputs  if  input  is  {10 , 20 , 15 , 18 , 20 , 12 , 18}
# a = input('Enter  Set  :  ') # {10 , 20 , 15 , 18 , 20 , 12 , 18}
# print(a) # '{10 , 20 , 15 , 18 , 20 , 12 , 18}'
# print(type(a)) # class str
# b = eval(a)
# print(b) # {10 , 20 , 15 , 18 ,  12}
# print(type(b)) # class set


#19
# Find  outputs  (Home  work)
# print({[10 , 20 , 30]}) # Error
# print({{10 , 20 , 30}}) # Error
# print({{}}) # Error
# print({(10 , 20 , 30)}) # {(10 , 20 , 30)}
# print({(10 , 20 , [30 , 40] , 50 , 60)}) # Error


#20
# How  to  print  set  in  differnet ways  (Home  work)
# a = {25 , True , 'Hyd' , 10.8}
# print('set  with  print  function')
# print(a) # {25, 10.8, 'Hyd', True}
# print('Iterate  elements  of  set  with  for  loop')
# # How  to  iterate  set  with  for  loop
# for ele in a:
#     print(ele)


#21
# Find  outputs  (Home  work)
# a = 'Hyd'
# b = True
# c = 25
# d = 1
# e = 'Hyd'
# s = {a , b , c , d , e} 
# print(s) # {'Hyd', True, 25, 1}
# print(len(s)) # 4
# print(type(s)) # class set


#22
# Find  outputs  (Home  work)
# s = {'Hyd',  25,  True,  10.8 }
# print(s)
# a , b , c , d = s
# print(a) # 'Hyd'
# print(b) # 25
# print(c) # True
# print(d) # 10.8 order might change for above 3 as well

#23
# Find  outputs  (Home  work)
# s = {'Hyd',  25,  True,  10.8 }
# print(s) 
# a , *b = s
# print(a) # 'Hyd' can be any of the element
# print(b) # [25, True, 10.8] order might change
# print(type(b)) # class list

#24
# Find  outputs  (Home  work)
# s = {'Hyd',  25,  True,  10.8 }
# print(s) # {'Hyd',  25,  True,  10.8 }
# a , *b , c = s
# print(a) # eg 'Hyd'
# print(b) # [25,True]
# print(c) # 10.8 order might change at every print

#25
# Find  outputs  (Home  work)
# s = {20 , 10 , 20 , 10}
# print(s) # {10,20}
# x , y = s 
# print(x) # 10
# print(y) # 20 

#26
# set()  function  demo  program  (Home  work)
# a = range(100 , 151 , 10)
# b = set(a) # {100, 110, 120, 130, 140, 150} any order
# print(b)
# c = [10 , 20 , 15 , 18 , 10 , 50 , 20 , 12 , 18]
# d = set(c) # {10,20,15,18,50,12} any order
# print(d)
# e = set('Rama  rAo')
# print(e) # {'R', 'a', '_', 'm', 'o', 'r', 'A'}
# # print(set(25)) # Error
# print(set()) # set()

'''
set()  function
-----------------
1) What  does  set(sequence)  do ?  ---> Converts  sequence  to  set

2) What  does  set(No-args)  do ?  ---> Returns  an  empty  set

3) How  many  arguments  can  set()  function  have ?  ---> Zero  (or) One  but  not  more  than  one

4) Is  set(non-sequence)  valid ?  ---> No  becoz  set()  function  expects  sequence  but  non-sequnce  is  passed
'''

#27
# add()  method  demo  program  (Home  work)
# a = set() 
# a . add(True) 
# a . add(25) 
# a . add(10.8)
# a . add(1)
# a . add('Hyd')
# a . add(25)
# a . add(None)
# a . add('Hyd')
# a . add(1.0)
# print(a) #{True, 25, 10.8, 'Hyd', None}
# a . add(10 , 20 , 30)  #Error
# a . add([10,20,30]) # Error

'''
add()   method
-----------------
1) What  does  add(x)  do ?  --->  Inserts   'x'  any  where  in  the  set  becoz  set  is  unordered

2) How  many  arguments  can  add()  method  have ?  --->  Single

3) Is  set . add(mutable-object)  valid ? --->  No  becoz  set  can  not  have  mutable  element

4) In  other  words,  argument  of  add()  method  should  be  immutable  object  only

5) What  does  set . add(sequence)  do  ?  --->  Inserts  sequence  any  where  in  the  set  but  not  elements  of  sequence
												                          (Like  append()  method  of  list  class)
'''

#28
# Find  outputs  (Home  work)
# a = {25 , 10.8 , 'Hyd' , True}
# tpl = (10 , 20 , 30)
# print(a) # {25 , 10.8 , 'Hyd' , True}
# print(id(a)) # 1000
# a . add(tpl) 
# a . add('Sec')
# print(a) # {25 , 10.8 , 'Hyd' , True, (10,20,30), 'Sec'}
# print(id(a)) # 1000
# print(len(a)) # 6
# a . add([100 , 200 , 300]) # error
# a . add(set()) # error
# a . add({ }) # error


#29
# Find  outputs (Home  work)
# s = set()
# tpl = (10 , 20 , 15 , 18)
# s . add(tpl)
# print(s) # {(10 , 20 , 15 , 18)}
# print(len(s)) # 1


#30
# update()  method  demo program  (Home  work)
# tpl = (10 , 20 , 15, 18 , 10 , 20)
# s = set() 
# s . update(tpl) 
# print(len(s)) # 4
# print(s) # {10 , 20 , 15, 18 }
# s . update(25) # error
'''
update()  method
--------------------
1) What  does  update(sequence)  do ?  --->  Inserts  elements  of  sequence  anywhere  in  the  set  but  not  sequence
											                         (Like  extend()  method  of  list  class)

2) Is  update(non-sequnece)  valid ?   ---> No  becoz  update()  method  expects  sequence  only

3) How  many  arguments  can  update()  method  have ?  ---> One  (or)  more
'''

#31
# Find  outputs  (Home  work)
# a = [10 , 20 , 30]
# b = {30 , 40,50 }
# c = (50 , 60 , 70)
# s = set() 
# s . update(a , b , c)
# print(s) # {10, 20, 30, 40, 50, 60, 70}
# print(len(s)) # 7
# s . add(a , b , c) # Error

#32
# Find  outputs  (Home  work)
# a = set()
# a . update('Rama Rao')
# print(a) # {'R', 'a', 'm', ' ', 'o'}
# print(len(a)) # 5
# a . update(3 + 4j , 10.8 , True) # Error

#33
# copy()  method  demo  program  (Home  work)
# a = {10 , 20 , 15 , 18}
# print(a) # {10 , 20 , 15 , 18}
# b = a . copy() 
# print(b) # {10 , 20 , 15 , 18}
# print(a  is  b) # False
# print(a  ==  b) # True
# c = a 
# print(a  is  c) # True


'''
What  does  copy()  method  do ?  ---> Returns  a  new  set  with  same  element
'''


#34
# pop()  method  demo  program  (Home  work)
# a = {25 , 10.8 , 'Hyd' , True}
# print(a)  # {25 , 10.8 , 'Hyd' , True}
# print(a . pop())  
# print(a . pop())  
# print(a . pop())  
# print(a . pop())  
# # print(a . pop()) 
# print(a) 
# b = {10 , 20 , 30 , 40}
# print(b . pop(2))  

'''
pop()  method
----------------
1) What  does  pop(No-args)  method  do ?  --->  Removes  first  element  of  the  set  and  returns  the  deleted  element

2) What  does  emptyset . pop()  do ?  ---> Raises  error

3) Is  set . pop(index)  valid ?  --->  No  becoz  set  is  not  indexed

4) How  many  arguments  can  pop()  method  have  ?  --->  Zero
'''

#35
# remove()  method  demo  program  (Home  work)
# a = {25 , 10.8 , 'Hyd' , True}
# print(a)  # {25 , 10.8 , 'Hyd' , True}
# a . remove('Hyd') 
# print(a)  # {25 , 10.8 , True}
# a . remove('Sec')   # error 

'''
remove()   method
----------------------
1) What  does  remove(x)  do ?  --->  Removes  'x'  from  the   set

2) What  does  remove(Invalid-element)  do ?  ---> Raises  error

3) What  is  the  argument  of  remove()  method ?  --->  Element  to  be  removed
'''

#36
# discard()  method  demo  program (Home  work)
# a = {25 , 10.8 , 'Hyd' , True}
# print(a) # {25 , 10.8 , 'Hyd' , True}
# a . discard('Hyd')
# print(a) # {25 , 10.8 , True}
# a . discard('Sec')
# print(a) # {25 , 10.8 , True}
# a . remove('Sec')  # Raises Error

'''
discard()  method
---------------------
1) What  does  discard(x)  do ?  ---> Removes  'x'  from  the  set

2) What  does  discard(Invalid-element)  do ?  ---> Nothing

3) In  other  words,  discard(invalid-element)  does  not  raise  error  nor  performs  deletion
'''

#37
# clear()  method  demo  program (Home  work)
# a = {10 , 20 , 15 , 18}
# print(a) # {10 , 20 , 15 , 18}
# a . clear()
# print(a) # set()
# print(len(a)) # 0

'''
What  does  clear()  method  do ?  --->  Removes  all  the  elements  of  set  and  set  becomes  empty
'''

#38
# union()  method  demo  program
# a = {10 , 20 , 30 , 40} 
# b = {30 , 40 , 50 , 60}
# c = a . union(b) 
# print(c)  # {10,20,30,40,50,60}
# print(type(c)) # class set 
# d = a | b  
# print(d) # {10,20,30,40,50,60}
# print(type(d)) # class set
# print(c  is  d) # False
# print(c  ==  d) # True
# print(a + b) # Error

'''
union()  method
------------------
1) What  does  a . union(b)  do ?  ---> Concatenates  sets  'a'  and  'b'  to  form  a  new  set   and  returns  the  new  set

2) a . union(b)
    Is  set  'a'   modified ?  --->  No  becoz  results  are  stored  in  a  new  set

3) Is  set . union(list)  valid  ?  ---> Yes  becoz  argument  of  union()  method  can  be  any  sequence  but  not  necessarily  set

4) What  is  another  way  to  concatenate  two  sets ?  ---> a | b

5) Is  set + set  valid ?  --->  No  becoz  sets  can  not  be  concatenated  with  +  operator

6) Is  set | list  valid ?  --->  No  becoz  operands  of  |  operator  should  be  either  sets  (or)  dictionaries

7) Is  list . union(set)  valid ?  ---> No  becoz  list  class  does  not  have  union()  method  
'''

#39
# Find  outputs  (Home work)
# a = {10 , 20 , 30 , 40}
# b = [30 , 40 , 50 , 60]
# print(a . union(b)) # {10,20,30,40,50,60}
# print(a | b) # Error 
# print(b . union(a)) # Error
# print(a + b) # Error 

#40
# intersection()   method  demo  program (Home  work)
# a = {10 , 20 , 30 , 40}
# b = {30 , 40 , 50 , 60}
# c = a . intersection(b)
# print(c)  # {30,40}
# print(type(c))  # class set
# d = a & b  
# print(d)  # {30,40}
# print(type(d)) # class set
# print(c  is  d) # False
# print(c  ==  d) # True

'''
intersection()  method
---------------------------
1) What  does  a . intersection(b)  do ?  --->  Returns  a  set  with  common  elements  of  sets   'a'  and  'b'

2) Is  set . intersection(list)  valid  ?  ---> 											
										Yes  becoz  argument  of  intersection()  method  can  be  any  sequence  but  not  necessarily  set

3) What  is  another  way  to  obtain  common  elements ?  ---> a & b

4) Is  set & list  valid ?  ---> No  becoz  operands  of  &  operator  should  be  sets  only

5) Is  list . intersection(set)  valid ?  --->  No  becoz  list  class  does  not  have  intersection()  method  
'''


#41
# difference()   method  demo  program  (Home  work)
# a = {10 , 20 , 30 , 40}
# b = {30 , 40 , 50 , 60}
# c = a . difference(b) 
# print(c) # {10,20} 
# print(type(c)) # class set
# d = a - b 
# print(d) # {10,20}
# print(type(d)) # class set
# print(c  is  d) # False
# print(c  ==  d) # True


'''
difference()  method
------------------------
1) What  does  a . difference(b)  do ? --->  Returns  a  set  with  those  elements  of  set  'a'  which  are  not  in  'b'

2) Is  set . difference(list)  valid  ?  ---> 											
										Yes  becoz  argument  of  difference()  method  can  be  any  sequence  but  not  necessarily  set

3) What  is  the  alternative  to  a . difference(b) ?  ---> a - b

4) Is  set - list  valid ?  ---> No  becoz  operands  of  -  operator  should  be  sets  only
'''


#42
# symmetric_difference()   method  demo  program  (Home  work)
# a = {10 , 20 , 30 , 40}
# b = {30 , 40 , 50 , 60}
# c = a . symmetric_difference(b)
# print(c) # {10,20,50,60}
# print(type(c)) # class set
# d = a ^ b
# print(d) # {10,20,50,60}
# print(type(d)) # class set
# print(c   is   d) # False
# print(c  ==   d) # True

'''
symmetric_difference()  method
---------------------------------------
1) What  does  a . symmetric_difference(b)  do ? ---> Returns  a  set  with  all  the  elements  of  sets   'a'  and  'b'  
						                                                             without  common  elements
																					 i.e.  Union  -  Intersection

2) Is  set . symmetric_difference(list)  valid  ?  ---> Yes  becoz  argument  can  be  any  sequence  but  not  necessarily  set

3) What  is  the  alternative  to  a . symmetric_difference(b) ?  ---> a ^ b

4) Is  set ^ list  valid ?  ---> No  becoz  operands  of  ^  operator  should  be  sets  only
'''

#43
# Find  outputs  (Home  work)
# a = {x * x  for   x   in   range(10)}
# print(a) 
# print(type(a)) # <class 'set'>

#44
'''
(Home  work)
Write  a  program  to  remove  duplicate  characters  of  the  string  using  set

1) Let  input  be   Rama  Rao
    What  is  the  output  ? ---> Ram<space>o

2) Both  input  and  output  are  strings

3) How  to  convert  string  to  set  ?  ---> set(string)
    How  to  convert  set  to  string ?  ---> '' . join(set)

4) What  is  the  result  of  str({'H' , 'y' , 'd'})  ? ---> "{'H' , 'y' , 'd'}"  but  not  'Hyd'
'''
# str = "Rama Rao"
# b =''.join(set(str))
# print(b)


#45
'''
Write  a  program  to  remove  duplicate  elements  of   list  using  set

1) Let  input  be  [False , 25 , 10.8 , 1  , 25 , 0 , 'Hyd' ,  10.8 , 1.0 , None , 'Sec' , 'Hyd' , True  ]
    What  is  the  output ?  ---> [False , 25 , 10.8 , 1 , 'Hyd' , None , 'Sec']

2) Both  input  and  output  are  lists
# '''
# def remove_duplicates(a):
#     How  to  remove  duplicate  elements  of  list  using  set
# # End  of  the  function	
# How  to  read  list
# How  to  call  remove_duplicates()  function
# How  to  print  the  result
# def remove_duplicates(a):
# 	unique = set(a)
# 	return list(unique)
# a = eval(input("Enter the list: "))
# print(remove_duplicates(a))


#46
'''
Write  a  program  to   obtain  common  elements  between  two  lists  using  sets

1) Let  1st  list  be  [10 , 20 , 30 , 40 , 50 , 60]  and  2nd  list  be  [30 , 40 , 70 , 80 , 20]
    What  is  the  output ?  ---> [20 , 30 , 40]

2) Both  input  and  output  are  lists
# '''
# def common_elements(a , b):
# 	How  to  return  list  with  common  elements  of  lists  'a'  and  'b'
# # End  of  the  function
# How  to  read  1st  list
# How  to  read  2nd  list
# How  to  call  common_elements()  function
# How  to  print  the  result
def common_elements(a , b):
    a_set = set(a)
    b_set = set(b)
    cmmn = a_set.intersection(b_set)
    return list(cmmn)

a = eval(input("Enter the list 1:"))
b = eval(input("Enter the list l2: "))

print(common_elements(a,b))

