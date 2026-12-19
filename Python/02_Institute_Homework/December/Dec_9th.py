#1
'''
Modify  the  following  program  with  walrus  operator

Hint:  Call  index()  method  only  once
'''
# a = [10 , 20 , 15 , 12 , 14 , 15 , 18 , 19 , 15 , 12 , 25]
# try:
# 	i = a . index(15)
# 	while  True:
# 		print(i)
# 		i = a . index(15 , i + 1)
# except:
# 	print(F'15  is  found  {a . count(15)}  times ')


#2
'''
(Tricky  program)


Write  a  function  to  determine  mode

1) What  is  mode ?  ---> The  element  which  is  repeated  maximum  number  of  times  in  the  list

2) Let  input  be  [12 , 20 , 18 , 15 , 10 ,  15 , 10 ,  15 ,  20 , 18 , 15 , 10 , 20 , 15 , 10]
    What  is  set(list) ?  --->	{12 , 20 , 18 , 15 , 10}
    How  many  times  is  first  element  12  repeated  in  the  list  ?  ---> 1
    How  many  times  is  2nd  element  20  repeated  in  the  list  ?  ---> 3
    How  many  times  is  3rd  element  18  repeated  in  the  list  ?  --->  2
    How  many  times  is  4th  element  15  repeated  in  the  list  ?  --->  5
    How  many  times  is  last  element  10  repeated  in  the  list  ?  --->  4
    What  is  the  mode  ?  --->  15

3) mode = 15
    ctr =  5
'''
# def  mode(a):
# 	How  to  return  the  mode
# # End  of  the  function	
# a = eval(input('Enter  List  :   '))
# print('Mode : ' ,  ???)
# def mode(a):
#     ctr = 0
#     mode_val = None
#     b = set(a)
#     for num in b:
#         present_count = a.count(num)
#         if present_count > ctr:
#             ctr = present_count
#             mode_val = num
#     return mode_val

# a = eval(input("Enter List : "))
# print("Mode: ", mode(a))

#3
#  Nested  List  demo  program  (Home  work)
# a = [[10 , 20 , 30 ,  40]  ,  [50 , 60 ,  70 , 80]  ,  [90 , 100 , 110 , 120] ]
# print(a)
# print(len(a))
# # print(How  to  print  1st  inner  list)
# print(a[0])
# # print(How  to  print  2nd  inner  list)
# print(a[1])
# # print(How  to  print  3rd  inner  list)
# print(a[2])
# # print(How  to  print  30)
# print(a[0][2])
# # print(How  to  print  80)
# print(a[1][3])
# # print(How  to  print  100)
# print(a[2][1])

#4
#  Find  outputs  (Home  work)
# a=[ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# print(How  to  print  1st   inner  list)
# print(a[0])
# print(How  to  print  2nd   inner  list)
# print(a[1])
# print(How  to  print  3rd   inner  list)
# print(a[2])
# print(How  to  print  number  of  elements  in  1st  inner  list)
# print(How  to  print  number  of  elements  in  2nd  inner  list)
# print(How  to  print  number  of  elements  in  3rd  inner  list)
# b = a[0]
# c = a[1]
# d = a[2]
# print(len(b))
# print(len(c))
# print(len(d))

#5
#  How  to  print  nested  list  in  differnent  ways
# a = [[10 , 20] , [30 , 40 ,  50] , [60 , 70 , 80 , 90]]
# print('Nested list  with  print function')
# # print(???)
# print(a)
# print('Each  inner  list   of   outer  list  without  indexes')
# # How  to  print  each  inner  list  of  list  'a'  without  using  indexes  (with  for  loop)
# for lst in a:
#     print(lst)
# print('Elements  in  the  form   of  matrix   without  using  indexes')
# # How  to   print  elements  of  each  inner  list  without  using  indexes  in  matrix style  (with  nested  loop)
# for outer_m in a:
#     for inner in outer_m:
#         print(inner, end= " ")
#     print()
# print('Elements  in  the  form   of  matrix  using  indexes')
# # How  to   print  elements  of  each  inner  list  using  indexes  in  matrix style (with  nested  loop)
# for i in range(len(a)):
#     for j in range(len(a[i])):
#         print(a[i][j], end=" ")
#     print()


#6
#  Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40] , [50 , 60] , [70 , 80]]
# for  x  in  a:
#     print(x)
# print()
# for  x , y  in  a:
# 	print(x , y , sep = '...')
# [10, 20]
# [30, 40]
# [50, 60]
# [70, 80]

# 10...20
# 30...40
# 50...60
# 70...80


#7
#  Find  outputs (Home  work)
# a = [[10 , 20 , 30] , [40 , 50 , 60] , [70 , 80 , 90]]
# for  x  in  a:
#     print(x)
# print()
# for  x , y ,  z  in   a:
# 	print(x , y , z , sep = '...')


#8
#  Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# for  x  in  a:
# 	print(x)
# for  x , y  in  a:
# 	print(x , y ,	sep = '...')


#9
#  Find  outputs  (Home  work)
# a = [[]]
# # print(How  to  print  inner  list)
# print(a[0])
# # print(How  to  print  inner  list  in  another  way)
# for x in a:
#     print(x)


#10
#  Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# for  x , y , *z in  a:
# 	print(x , y ,	z , sep = '...') #10...20...[]
#                                     #30...40...[50]
#                                     #60...70...[80, 90]
# print()	
# for  x , *y , z in  a:
# 	print(x , y ,	z , sep = '...') #10...[]...20
#                                     #30...[40]...50
#                                     #60...[70, 80]...90
# print()	
# for  *x , y , z in  a:
# 	print(x , y ,	z , sep = '...') #10...[]...20
#                                     #30...[40]...50
#                                     # 60...[70, 80]...90
# print()	
# for  *x , y , *z in  a: 
# 	print(x , y ,	z , sep = '...') # error


#11
# Tricky  program
#  Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# print(a) # [[10, 20], [30, 40, 50], [60, 70, 80, 90]]
# b = a . copy()
# a[0][1] = 25
# a[1][2] = 55
# a[2][3] = 95
# print(b) # [[10, 25], [30, 40, 55], [60, 70, 80, 95]]


#12
'''
Write  a  function  to  return  transpose  a  matrix
  
1) Let  input  be  [[10 , 20 ,  30] , [40 , 50 , 60]]
	What  is  the  output  ?  --->  [[10 , 40] , [20 , 50] , [30 , 60]]	
'''
# a = [[10 , 20 ,  30] , [40 , 50 , 60]]
# for x in a:
#     for y in x:
#         print(y , end=" ")
#     print()


#13
# #  Find  outputs  (Home  work)
# a = [[10 , 'Rama' , 1000.0] , [20 , 'Sita' , 2000.0] , [15 , 'Rajesh' , 3500.0] , [18 , 'Kiran' , 2800.0] , [5 , 'Amar'  ,5000.0] ]
# print(sorted(a))
# print(sorted(a , reverse = True))
# print(a)
# [[5, 'Amar', 5000.0], [10, 'Rama', 1000.0], [15, 'Rajesh', 3500.0], [18, 'Kiran', 2800.0], [20, 'Sita', 2000.0]]
# [[20, 'Sita', 2000.0], [18, 'Kiran', 2800.0], [15, 'Rajesh', 3500.0], [10, 'Rama', 1000.0], [5, 'Amar', 5000.0]]
# [[10, 'Rama', 1000.0], [20, 'Sita', 2000.0], [15, 'Rajesh', 3500.0], [18, 'Kiran', 2800.0], [5, 'Amar', 5000.0]]


#14
# Write  a  program  to  create  a  list  with  cubes  of  2 , 4 , 6 , 8 , 10  with  list  comprehension (Home  work)
# a = [x**3 for x in range(1,11) if x%2==0]
# print(a)


#15
'''
(Home  work)
Write  a  program  to  extract  1st  character  of  each  string  in  capital  letters  in  a  list  of  srings  without  comprehension

Let  input  be   ['hyd' , 'pune' , 'chennai' , 'vijayawada']
What  is  the  output ?  ---> ['H' , 'P' , 'C' , 'V']
'''
# Uppercase = []
# cities = ['hyd' , 'pune' , 'chennai' , 'vijayawada']
# for words in cities:
#     Uppercase.append(words[0].upper())
# print(Uppercase)


#16
'''
(Home  work)
Repeat   previous  program  with  comprehension

Input :  ['hyd' , 'pune' , 'chennai' , 'vijayawada']

Output :  ['H' , 'P' , 'C' , 'V']
'''
# cities = ['hyd' , 'pune' , 'chennai' , 'vijayawada']
# uc = [words[0].upper() for words in cities]
# print(uc)


#17
'''
Write  a  program  to  append  each  word  of  the  sentence  and  its  length  to  a  list
(word  should  be  in  capital  letters)  without  comprehension

Let  input  be   hyd  is  green  city
What  is  the  output ?  --->  [['HYD' , 3] , ['IS' , 2] , ['GREEN' , 5] , ['CITY', 4]]
'''
# result = []
# sen = 'hyd  is  green  city'
# sentence = sen.split()
# for word in sentence:
#     result.append([word.upper(), len(word)])

# print(result)


#18
# sen = 'hyd  is  green  city'
# sentence = sen.split()
# result = [[word.upper(), len(word)] for word in sentence]
# print(result)


#19
'''
Write  a  program  to  add  two  lists  of  unequal  length  without  comprehension

Let  1st  list  be  [10 , 20 , 30 , 40 , 50 , 60 , 70]  and  2nd  list  be  [100 , 200 , 300 , 400]
What  is   the  result ?  --->  [10 + 100 , 20 + 200 , 30 + 300 , 40 + 400]
'''
# l1 = [10 , 20 , 30 , 40 , 50 , 60 , 70]
# l2 = [100 , 200 , 300 , 400]
# result = []

# for i in range(min(len(l1), len(l2))):
#     result.append(l1[i] + l2[i])

    
#20
# l1 = [10 , 20 , 30 , 40 , 50 , 60 , 70]
# l2 = [100 , 200 , 300 , 400]
# result = [l1[i] + l2[i] for i in range(min(len(l1), len(l2)))]
# print(result)

#21
'''
Write   a  program  to  initialize  a  nested  list  with  zeroes  without  comprehension

Let inputs  be  3  and  4
What  is  the  output ?  --->  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]

Hint:  Use  repetition  operator  *
'''
# ip1 = 3
# ip2 = 4
# result = []
# for i in range(ip1):
#     for j in range(ip2):
#         result.append([0]*j)
# print(result)


#22
'''
(Home  work)
Repeat   previous  program  with  comprehension

Inputs :  3  and  4

Output :  [[0 , 0 , 0 , 0] , [0 , 0 , 0 , 0] , [0 , 0 , 0 , 0]]
'''

#23
#  Write   a  program  to  print  even  numbers  between  1  and  20  with  comprehension
# even = [i for i in range(1,21) if i%2==0]
# print(even)

#24
'''
Repeat  previous  program  with  comprehension  and  without  using  if

Output: [Even  numbers  between  1  and  20]
'''
# even = [i for i in range(2,21,2)]
# print(even)

#25
'''
Write  a  program  to  print  those  squares  of  1 , 2 , 3 , 4 , ... 20  which  are  divisible   by  2  with  comprehension

What  is  the  output ?  --->  [4 , 16 , 36 , ... ,  400]
'''
# squares = [i*i for i in range(2,21,2)]
# print(squares)

#26
# same program

#27
'''
Write  a  program  to  concatenate  each  character  of  1st  string  with  every  character  of   2nd  string  with  comprehension

Let  1st string  be  HYD  and   2nd string  be   PUNE
What  is  the  result  ?  --->  ['HP' , 'HU' , 'HN' , 'HE' , 'YP' , 'YU' , 'YN' , 'YE' , 'DP' , 'DU' , 'DN' , 'DE']

Hint: Same  as  previous  program
'''
# first_str = 'HYD'
# sec_str = 'PUNE'
# new_lst = [x+y for x in first_str for y in sec_str]
# print(new_lst)

#28
'''
Write  a  program  to  convert  a  nested  list  to  list  without  comprehension

Let  input  be  [ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
What  is  the  output ?  --->  [10 , 20 , 30 , 40 , 50 , 60 , 70 , 80 , 90]
'''
# lst = [ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# whole_lst = []
# for  inner in lst:
#     for ele in inner:
#         whole_lst.append(ele)
# print(whole_lst)

#29
# lst = [ [10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# whole_lst = [ele for  inner in lst for ele in inner]
# print(whole_lst)

#30
# Find  outputs (Home  work)
# a = [[10 , 20] , [30 , 40 , 50] , [60 , 70 , 80 , 90]]
# b = [ x  for  x  in  a  for  y  in  x]
# print(b)

#31
#  Nested  comprehension  demo  program (Home  work)
# a = [ [ j  for   j  in   range(i)]   for   i   in   range(5)]
# print(a)

#32
'''
Write  a  program  to  determine  elements  which  are  closer  to  zero

Array  :     5      -5      0       7     -7     3    -3
                 0        1       2      3      4      5     6

Which  elements  are  closer  to  zero ?  --->  [-3 , 3]
'''
# def  closer_to_zero(a):	
# 		How  to  return  list  of  two  elements  which  are  closer  to  zero
# # End  of  the  function
# How  to  read  a  list  of  +ve  and  -ve  elements
# How  to  call  closer_to_zero()  function
# How  to  print  the  resul
def  closer_to_zero(a):
    for x in a:
        if 
