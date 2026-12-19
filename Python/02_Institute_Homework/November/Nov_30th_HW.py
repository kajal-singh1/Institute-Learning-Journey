#1
'''
Write  a  function  to  return  distinct  vowels  of  the  string  without  using  set

1) Let  input  be   RaMA  rAo
    What  is  the  output ?  ---> AO

2) Same  as   prog12a  with  minor  changes

3) What  does  'hyd' . upper()  do ? ---> Returns  'HYD'
'''
# def   distinct_vowels(a):
# 	How  to  return  string  with  distinct  vowels
# # End  of  the  function	
# How  to  read  mixed  case  string  
# How  to  call  distinct_vowels()  function
# How  to  print  the  result
# def   distinct_vowels(a):
#     caps = a.upper()
#     vowels = 'AEIOU'
#     distinct = []
#     for x in caps:
#         if x in vowels:
#             distinct.append(x)
#     return set(distinct)

# a = input("Enter String: ")
# print(distinct_vowels(a))

# 2
# Write  a  function  which  returns  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
# def  has_duplicates(??):
#     return  True  if  list  has   duplicate  elements  and  False  if  all  the  elements  are  unique
# # End  of  the  function
# How  to  read  list
# How  to  call  has_duplicates()  function
# How  to  print  the  result  i.e. True / False/
# def  has_duplicates(a):
#     set_a = set(a)
#     if len(set_a) == len(a):
#         return False
#     return True

# a = list(map(int, input("Enter list seperated by spaces: ").split()))
# if has_duplicates(a):
#     print("Contains Duplicates")
# else:
#     print("No Duplicates")


#3
'''
Write  a  program  to  print  tables  1 , 2 , 3 .... n   pagewise

1) What  is  to  be  printed  in  general ?  --->  Table  'i'  where  'i'  varies  from  1  to  n

2) Import   table()  function  defined  in  prog16a   but  do  not  rewrite

3) Do  not  print  all  the  tables  simultaneously
    i.e.  print  tables  one  at  a  time
'''	
# How  to  read  value  of  'n'
# How  to  print  tables  1  to  'n'   one  at  a  time  but  not  all  simitaneously
# import os
# import subprocess
# from Nov_28th_HW import table
# def table_pagewise(n):
#     for i in range(1, n+1):
#         table(i)
#         # os.system('pause')
#         # os.system('cls')
#         subprocess.run('pause', shell= True)
#         subprocess.run('cls', shell= True)

# n = int(input("Enter value for n: "))
# table_pagewise(n)

#4
# Find outputs  (Home  work)
# print( 'green'   in   'Hyd  is  green  city') 
# print('day'   in   'Sankar  dayal  sarma') 
# print('Green'   in   'Hyd  is  green  city')
# print('d  is'   in   'Hyd  is  green  city')   
# print('dis'   in   'Hyd  is  green  city')  
# print('iniv'   in   'Srinivas')   
# print('iniv'   not   in   'Srinivas')

#5
'''  (Home  work)
Slice  demo  program
0      1       2        3      4       5       6       7
R      a      m        a               R       a       o
-8    -7     -6      -5     -4      -3     -2      -1
'''
# a = 'Rama Rao'
# print(a [ : 7 : 2])
# print(a [ : 7])
# print(a [2 : 4])
# print(a [2 : ])
# print(a [ : 4 ])
# print(a [ : : 2])  #  a[0 : 8 : 2]  --->  string  from  indexes  0  to  7  in  steps  of  2  i.e.  Rm<space>a
# print(a [-6 : -1])
# print(a [-6 : ])
# print(a [: -4 : -1])
# print(a [-3 : -1])
# print(a [-3 : ])
# print(a [ : : ])
# print(a [ : ])
# print(a [ : : -1])
# print(a [ : : -2])  #  a[-1 : -9 : -2]  --->  string  from  indexes  -1   to  -8  in  steps  of   -2  i.e. oRaa
# print(a [ -2 : : -2])
# print(a [2 : 8])
# print(a [2 : 8 : -1])
# print(a [ : -6 : -1])
# print(a [2 : -3])
# print(a [1 : 6 : 2])
# print(a [ : -5 : -5])
# print(a [2 : -5])
# print(a [2 : -5 : 2])
# print(a [ : 0 : -1])
# print(a [-5 : 0 : -2])

#6
'''
Write  a  function  to  concatenate  two  strings  separated  by  space  but  swap  first  two
characters  of  the  two  strings.
Assume  that  each  string  has  a   minimum  of  two  characters

Let  inputs  be  Java  and  Python
What  are  the  outputs ?  --->  Pyva<space>Jathon
'''
# def  concat(???):
# 	How  to  return  the  result  (or)  message
# # End  of  the  function	
# How  read  1st  string
# How  read  2nd  string
# How  to  call  concat()  function
# How  to  print  the  result
# def  concat(a,b):
#     a_two = a[:2]
#     b_two = b[:2]
#     a = b_two + a[2:]
#     b = a_two + b[2:]
#     result = a + ' ' + b
#     return result

# a = input("Enter String a: ")
# b = input("Enter String a: ")
# print(concat(a,b))

#7
'''
Write  a  function  to  return  first  two  and  the  last  two  characters  of  the  string
Return  an  empty  string  if  string  has  less  than  four  characters

1) Let  input  be  PYTHON
    What  is  the  output ?  ---> PYON

2) Let  input  be  Hyd
    What  is  the  output ?  --->  Nothing
'''
# def  first_last(???):
# 	How  to  return  first  two  and  last  two  characters  of  the  string  and 
# 	return  an  empty  string  if  string  has  <  4  characters
# # End  of  the  function	
# How  to  read  a  string
# How  to  call  first_last()  function
# How  to  print  the  result
# def first_last(a):
#     if len(a) < 4:
#         return ''
#     else:
#         a = a[:2] + a[-2:]
#         return a

# a = input("ENter the string for a: ")
# print(first_last(a))

#8
'''
Write  a  program  to  print  all  the  rotations  of  the  string

Let  input  be  SPACE    
What  are  the  outputs ?  --->  SPACE
										          PACES
												  ACESP
												  CESPA
												  ESPAC
'''
# def  rotate(???):
# 	How  to  print  all  the  rotations  of  string
# #	End  of  the  function
# How  to  read  a  string
# How  to  call  rotate()  function
# def  rotate(a):
#     for i in range(len(a)):
#         rotations = a[i:]+a[:i]
#         print(rotations)

# a = input("Enter the string: ")
# rotate(a)

#9
'''
Write  a  function  to  merge  two  strings  to  form  a  new  string

1) Let  inputs  be    HYD   and   VAMSI
   What  is  the  output  ?  --->  HVYADMSI

             0     1    2
a  --->   H     Y    D

              0    1     2     3    4
b  --->    V    A    M    S    I


i       a[i]        b[i]          c
--------------------------------------------------------
                                    ''
0      'H'         'V'         '' + 'H' + 'V' =  'HV'      									

1      'Y'         'A'         'HV' + 'Y' + 'A' =  'HVYA'      									

2      'D'         'M'         'HVYA' + 'D' + 'M' =  'HVYADM'      									
--------------------------------------------------------
Concatenate  remainging  characters   of  the  other  string  to  object  'c'
What  is  the  final  result ?  --->  'HVYADMSI'
'''
# def  merge(????):
# 	How  to  return  merge  of  the  two  strings
# # End  of  the  function		
# How  to  read  1st  string
# How  to  read  2nd  string
# How  to  call  merge()  function
# How  to  print  the  result
# def merge(a, b):
#     merge = ''
#     for i in range(len(a)):
#         for j in range(len(b)):
#             merge += a[i] + b[j]
#         return merge

# a = input("Enter string a: ")
# b = input("Enter string b: ")
# print(merge(a,b)) 

#10
## len()  function  demo  program  (Home  work)
# print(len('Hyd'))  
# print(len('Rama Rao'))
# print(len('9247'))
# print(len('+-$'))
# print(len(''))
# print(len(' '))
# print(len('A2#'))
# print(len(3456))
# print('Sec'. len())
'''
What  does  len(str)  do  ?  ---> Returns  number  of  characters  in  the  string
''' 

#11
# chr()  function  demo  program
# print(chr(65))  #  Converts  unicode  value  65  to  'A'
# print(chr(90))
# print(chr(97))
# print(chr(122))
# print(chr(48))
# print(chr(57))
# print(chr(36))
# print(chr(32))
'''
What  does  chr(x)  do ?  ---> Returns  that  character  whose  unicode  value  is  'x'
'''

# ord()  function  demo  program
# print(ord('A'))  #  Unicode  value  of  'A"  i.e. 65
# print(ord('Z'))
# print(ord('a'))
# print(ord('z'))
# print(ord('0'))
# print(ord('9'))
# print(ord('$'))
# print(ord(' '))
'''
ord()  function
------------------
1) What  does  ord(ch)  do ?  --->  Returns  unicode  value  of  the  character

2) What  are  the  unicode  values  of  'A'  -  'Z' ?  --->  65  to  90
    What  are  the  unicode  values  of  'a'  -  'z' ?  --->  97  to  122
    What  are  the  unicode  values  of  '0'  -  '9' ?  ---> 48  to  57

3) What  is  another  name  of  unicode ?  ---> Extended  Ascii

4) chr()  and  ord()  are  quite  opposite  functions
'''

'''
Input : A4M3Z5D2

Output :  AEMPZ_DF

 0     1     2     3    4    5    6     7
 A    4     M    3    Z    5    D     2


Iteration        i       a[i]      a[i + 1]         out
--------------------------------------------------------------------------------
                                                             ''
     
	 1               0        'A'         '4'           '' + 'A' + 'E' = 'AE'
     
	 2              2        'M'         '3'           'AE' + 'M' + 'P' = 'AEMP'
	 
	 3              4        'Z'         '5'           'AEMP' + 'Z' + '_' = 'AEMPZ_'
	 
	 4              6        'D'         '2'           'AEMPZ_' + 'D' + 'F' = 'AEMPZ_DF'                                                             
-----------------------------------------------------------------------------------
Hint: Use  chr()  and  ord()  functions
'''
# def  next(a):
# 		How  to  return  the  result  (or)  message
# # End  of  the  function		
# How  to  read  string
# How  to  call  next()  function
# How  to  print  the  result