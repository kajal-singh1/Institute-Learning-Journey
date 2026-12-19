#1
#  Write  a  program  to  print  tables  like  a  slide  show
# How  to  read  number  of  tables
# How  to  print  tables  1  to  'n'   with  a  time  gap  of  5  seconds
# import time
# import os
# def table(n):
#     for i in range(1, 11):
#         print(f"{n} * {i} = {n*i}")
# def print_table(n):
#     for i in range(1, n+1):
#         table(i)
#         time.sleep(2)
#         os.system('cls')
# n = int(input("Enter the number: "))
# print_table(n)

#2
'''
Modify  following  program  with  walrus  operator

Hint:  Combine  lines  7 , 8  and  10  to  a  single  line  with  walrus  operator
'''
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his cityi'
# index = a . find('is')
# while  index != -1:
# 	print(index)
# 	index = a . find('is' , index + 1)
# print('End')


#3
# Modify  the  following  program  with  index()  method
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his cityi'
# try:
#     index = a . index('is')
#     while  index != -1:
#         print(index)
#         index = a . index('is' , index + 1)
#     print('End')
# except:
#     print("Index is out ")


'''
index()  method
-------------------
It  is  same  as  find()  method  except  that  it  raises   error (but  not  -1) when  string  is  not  found

Syntax :  Same  as   find()  method
'''

#4
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'
# index = a . rfind('is')
# while  index != -1:
# 	print(index)
# 	index = a . rfind('is' , 0, index)
# print('End')

#5
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'
# try:
#     index = a . rindex('is')
#     while  index != -1:
#         print(index)
#         index = a . rindex('is' , 0, index)
# except:
#     print("End")

#6
#  count()  method  demo  program (Home  work)
# a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'
# print(a . count('is')) # 4
# print(a . count('is' , 19 , 48)) # 3
# print(a . count('was')) # 0
# print(a . count('is' , 25)) # 2


'''
count()
---------
1) What  does  str1 . count(str2)  do ? --->  Returns  number  of  times  str2  is  found  in  str1

2) What  does  str1 . count(str2 , x)  do ? ---> 
															Returns  number  of  times  str2  is  in  str1  between  indexes  x  and  len(str1) - 1														

3) What  does  str1 . count(str2 , x , y)  do ? --->														
														Returns  number  of  times  str2  is  found  in  str1  between  indexes  x  and  y - 1													
'''

#7
#  Find  outputs  (Home  work)
# a = 'Hyd is\tgreen\ncity.Hyd is\thitec\ncity.Hyd is\this\ncity'
# print(a . count(' ')) # 3
# print(a . count('\t')) # 3
# print(a . count('\n')) # 3


#8
'''
Write  a   function  to  return  the  char  which  is  repeated  max  number  of   times

Input  :  RAMA RAO
Convert  input  to  set :   {'R' , 'A' , 'M' , ' ' , 'O'}

How  many  R's  are  in  the  string ?  --->  2

How  many  A's  are  in  the  string ?  ---> 3

How  many  M's  are  in  the  string ?  ---> 1

How  many  spaces  are  in  the  string ?  --->  1

How  many  O's  are  in  the  string ?  --->  1

ctr = 3

mode =  'A'

What  is  the   result ?  ---> 'A'
'''
# def  mode(a):
# 	How  to  return  the  first  char  which  is  repeated  max  number  of  times
# # End  of  the  function
# How  to  read  string
# How  to  call  mode()  function
# How  to  print  the  result
# ip = 'rama rao'
# # set_ip = set(ip)
# freq = {} 
# crt = 0
# for i in ip:
#     if i not in freq:
#        freq[i] = 1
#     else:
#        freq[i] += 1
# maxi = max(freq.values())
# for k, v in freq.items():
#    if v == maxi:
#       print(k, maxi)


#9
# raw_input = 'A:+2,B:-1,B:+4'
# freq = {}
# split_ip = raw_input.split(',')
# for x in split_ip:
#     char, num = x.split(":")
#     num = int(num) 
#     if char in freq:
#         freq[char] += num
#     else:
#         freq[char] = num

# print(freq)

#  replace()  method  demo  program
# a = 'Hyd  is  green  city.  Hyd  is  hitec  city.  Hyd  is  his  city'
# b = a . replace('is' , 'was')
# print(b) # Hyd  was  green  city.  Hyd  was  hitec  city.  Hyd  was  hwas  city
# print(a) # Hyd  is  green  city.  Hyd  is  hitec  city.  Hyd  is  his  city


'''
replace()  method
---------------------
1) What  does  replace(x , y)  do ?  --->  Returns  a  string  where  every  occurance  of  'x'  is  replaced  with  'y'

2) a . replace(x , y)
    Is  object  'a'  modified ?  --->  No   becoz  str  object  is  immutable

3) a = a . replace(x , y)
    Is  it  valid ?  --->  Yes  and  it  modifies  reference  but  not  object
     					   	      i.e.  Ref  'a'  points  to  the  new  string
'''

#10
'''
Write  a  program  to  replace  every  occurance  of  first  character  in  the  string  with  '*'  except  first  character

Let  input  be  'babble'
What  is  the  output ?  ---> ba**le
'''
# def  replace(???):
# 		How  to  return  the  result
# #  End  of  the  function		
# How  to  read  a  string
# How  to  call  replace()  function
# How  to  print  the  result	
# def replaced(s, r, re):
#     first = s[:1]
#     s_mani = s[1:]
#     rplce = s_mani.replace(r, re)
#     return first+rplce
# s = input("Enter the string: ")
# r = input("Enter the character to be replaced: ")
# re = input("Enter element with character need to be replaced:")
# print(replaced(s, r, re))

#11
# Find  outputs (Home  work)
# a = '15:36:48'
# print(a . split(':')) # ['15', '36', '48']
# print(a) # 15:36:48
    
#12
# Find  outputs  (Home  work)
# a = 'Hyd\nis green\tcity'
# print(a . split(' ')) # ['Hyd\nis', 'green\tcity']
# print(a . split()) # ['Hyd', 'is', 'green', 'city']
# print(a . split('green')) # ['Hyd\nis ', '\tcity']
# print(a . split(''))

#13
# Find  outputs  (Home  work)
# a = 'Hyd	is	green	city' #  There  is  tab  between  the  words
# print(a . split('\t')) # ['Hyd', 'is', 'green', 'city']
# print(a . split()) # ['Hyd', 'is', 'green', 'city']
# print(a . split(' ')) # ['Hyd\tis\tgreen\tcity']

#14
# Find  outputs (Home  work)
# a = 'Hyd   is   green   city'  #  There  are  3  spaces  between  the  words
# print(a . split()) # ['Hyd', 'is', 'green', 'city']
# print(a . split(' ')) # ['Hyd', '', '', 'is', '', '', 'green', '', '', 'city']

#15
# Find  outputs  (Home  work)
# a = 'www.gmail.com'
# print(a . split('.')) # ['www', 'gmail', 'com']

#16
'''
Write  a  program  to  evaluate  an  expression  which  contains  only  +  symbols
Let  input  be  23 + 456 + 7 + 8912

Print  the  sum

Hint:  Use  split()  method
'''
# def  evaluate(a):
# 	How  to  return  the  result  (or)   message
# # End  of  the  function	
# How  to  read  the  expression
# How  to  evaluate()  function
# How  to  print  the  result
# def evaluate(a):
#     splitted = a.split('+')
#     total = 0
#     for num in splitted:
#        num = int(num)
#        total += num
#     return total
# a = input("ENter the string: ")
# print(evaluate(a))

#17
'''
Write  a  function  to  convert  time  string  into  seconds

1) Let  input  be  15 : 38 : 46
   What  is  the  output ? ---> 15 * 3600 + 38 * 60 + 46

2) What  is  the  range  of  hours ?  ---> 0  to  23
    What  is  the  range  of  minutes ? ---> 0  to  59
    What  is  the  range  of  seconds ?  ---> 0  to  59
'''
# def  eval(a):    	
# 	How  to  convert  hh : mi : ss  to  seconds
# # eval('15:48:60')
# How  to  read  time  string
# How  to  call  eval()  function
# How  to  print  the  result
# def time(a):
#     splitted_ip = a.split(':')
#     h ,m, s = splitted_ip
#     h, m, s = int(h), int(m), int(s)

#     while (h<0 or h>23) or (m<0 or m>59) or (s<0 or s>59):
#         a = input("Invalid Time,Reenter (HH:MM:SS):")
#         splitted_ip = a.split(':')
#         h ,m, s = splitted_ip
#         h, m, s = int(h), int(m), int(s)
#     return h*3600 + m*60  + s

# a = input("Enter time seperated by colon: ")
# print(time(a)) 


#18
#  join()   method  demo  program
# a = ['15' , 'Aug' , '1947']
# print('-' . join(a))  #   15-Aug-1947
# print('' . join(a))   #   15Aug1947
# print(' ' . join(a))  #   15 Aug 1947     
# print(a . join(':'))  #  Error
# print(join(a))  


'''
join()  method
-----------------
1) What  does  join()  method  do ?  --->  Joins  a  sequence  of  strings  with  the  delimeter  to  form  a  new  string

2) What  is  the  argument  of  join()  method ?  ---> Sequence  of  strings

3) What  does  join()  method  return ?  ---> The  joined  String

*4) In  other  words,  join()  method  converts  sequence  of  strings  to  a  string

5) Finally  join()  method  converts  list / tuple / set  to  a   string

6) a = (15 , 'Aug' , 1947)
    Is  '/' . join(a)  valid ?  --->  No  becoz  tuple  does  not  have  strings

7) What  is  the  difference  between  split()  and  join()  methods ?  --->														
														split()  method  converts  string  to  a   list  of  strings but
														join()  method  converts  a  sequence  of  strings  to  a  string

8) In  other  words,  split()  and  join()  are  quite  opposite  methods


Note:
1) 'Hyd' . method()
    Where  is  the  method  searched  and  why ?  ---> In  str  class  becoz  method  is  called  wrt  string

2) [10 , 20 , 30] . method()
    Where  is  the  method  searched  and  why ?  ---> In  list  class  becoz  method  is  called  wrt  list
	
3) (10 , 20 , 30) . method()
    Where  is  the  method  searched  and  why ?  --->  In  tuple  class  becoz  method  is  called  wrt  tuple
	
4) {10 , 20 , 30} . method()
    Where  is  the  method  searched  and  why ?  --->  In  set  class  becoz  method  is  called  wrt  set
	
5) {10 : 20 , 30 : 40} . method()
    Where  is  the  method  searched  and  why ?  --->  In  dict  class  becoz  method  is  called  wrt  dictionary
	
6) function()
    Where  is  the  function  searched  and  why ?  --->  In  current  module  and  in  builtins  becoz  it  is  not  called  wrt
																		              any  object	
'''

#19
#  Find  outputs  (Home  work)
# a = ['15' , '36' , '48']
# print(':' . join(a)) # 15:36:48
# b = ('Hyd' , 'is' , 'green' , 'city')
# print(' ' . join(b)) # Hyd is green city
# c = {'10' , '20' , '15' , '25' , '52'}
# print(',' . join(c)) # 10,20,15,52,25
# d = ['www' , 'gmail', 'com']
# print('.' . join(d)) # www.gmail.com
# e = [15 , 36 , 48]
# # print(':' . join(e)) # error
# f = ['Sankar' , 'Dayal' , 'Sarma']
# print('' . join(f)) # SankarDayalSarma
# g = range(5)
# # print('-' . join(g)) # Error

#20
# startswith()  method  demo  program  (Home  work)
# a = 'Hyderabad is green city'
# print(a . startswith('Hyd'))  # True
# print(a . startswith('Sec'))  # False
# print(a . startswith('hyd'))  # False
# print(a . startswith('green' , 13))  # True
# print(a . startswith('is' , 10 , 20)) # True

'''
startswith()  method
-------------------------
1) str1 . startswith(str2) 
   What  does  it  do ?  --->  Returns  True  when  str1  starts  with  str2  and  False  otherwise

2) str1 . startswith(str2 , x) 
    What  does  it  do ?  ---> Returns  True  when  str1  starts  with  str2  from  index  'x'  and  False  otherwise

3) str1 . startswith(str2 ,  x , y) 
    What  does  it  do ?  --->  Returns  True  when  str1  starts  with  str2  between  indexes  x  and  y - 1  and  False  otherwise
'''

#21
# endswith()  method  demo  progrram (Home  work)
# a = 'Hyd is green city'
# print(a . endswith('city'))  # True
# print(a . endswith('town'))  # False
# print(a . endswith('green' , 3 , 12))  # True
# print(a . endswith('green' , 3 , 13))  # False
# print(a . endswith(' ' , 3 , 13))  # True
# print(a . endswith('city' , 13)) # True


'''
endswith()  method
-------------------------
1) str1 . endswith(str2) 
   What  does  it  do ?  --->  Returns  True  when  str1  ends  with  str2  and  False  otherwise

2) str1 . endtswith(str2 , x , y) 
    What  does  it  do ?  ---> Returns  True  when  str1  ends  with  str2  between  indexes  x  and  y - 1  and  False  otherwise
	
3) str1 . endtswith(str2 , x) 
    What  does  it  do ?  --->  Returns  True  when  str1  ends  with  str2  between  indexes  x  and  len(str1) - 1  and  False  otherwise	
'''

#22
'''
Write  a  program  to  append  'ing'  to  input  string.
Append  'ly'  to  the  string  if  the  string  already  ends  with  'ing'.
Leave  the  string  unchanged  if  string  has  lessthan  three  characters

1) What  is  the  output  if  input  is  'interest' ?  ---> interesting

2) What  is  the  output  if  input  is  'interesting' ? ---> interestingly

3) What  is  the  output  if  input  is  Hi ?  ---> Hi  itself
'''
# def  f1(a):
# 	return  the  result
# # End  of  the  function			
# How  to  read  a  string
# How  to  call  f1()  function
# How  to  print  the  result
# def f1(a):
#     if a.endswith('ing'):
#         return a+'ly'
#     elif len(a) < 3:
#         return a
#     else:
#         return a+'ing'
# a = input("Enter string: ")
# print(f1(a))


#23
#  isalpha()  method  demo  program (Home  work)
# print('Hyd'  . isalpha())  #   True
# print('Rama  Rao'  . isalpha())  # False
# print('Hyd4'  . isalpha())  #   False
# print('Hyd$'  . isalpha())  #  False 
# print('9247'  .  isalpha())  # False
# print('+-$'    .  isalpha())  # False 
# print('A2#'  .   isalpha())  # False
# print(''  .  isalpha())   #   False
# print(' '  .  isalpha())  # False

'''
isalpha()  method
---------------------
1) When  does  the  method  return  True ? ---> When  every  character  of  the  string  is  an  alphabet

2) When  does  it  return  False  ?  --->  When  string  has  at  least  one  digit (or) special  character
																			    (or)
															   when  string  does  not  have  alphabets 
'''


#24
# isspace()  method  demo  program  (Home  work)
# print('\n  A\t' . isspace()) #   False
# print('\n  \t' . isspace())  #  True
# print('\n  7\t' . isspace())  #  False
# print('\n' . isspace())  # True 
# print('\n  $\t' . isspace()) # False
# print('\t' . isspace())   # True
# print('' . isspace())  #   False
# print(' ' . isspace())  # True

'''
isspace()  method
---------------------
1) When  does  it  return  True ?  ---> When  every  character  of  the  string  is  white  space  character

2) When  does  it  return  False ?  --->  When  string  has  at  least  one  alphabet, digit (or)  special  character
																		(or)
															  when  string  does  not  have  white  spaces
'''


#25
# isupper()  method  demo  program  (Home  work)
# print('HYd' . isupper())  #   False
# print('HYD' . isupper())  #  True
# print('9247' . isupper())  #  False
# print('RAMA  RAO' . isupper())  # True
# print('+-$' . isupper())  # False
# print('HYD123' . isupper())  # True
# print('HYD+-$' . isupper())  # True
# print('' . isupper())  # False  
# print('A2#' . isupper())  # True

'''
isupper()  method
----------------------
1) When  does  the  method  return  False ?  ---> When  string  has  at  least  one  lowercase  alphabet
																								(or)
															                 When  string  does  not  have  uppercase  alphabets 

2) When  does  it  return  True ?  ---> When  string  does  not  have  lowercase  alphabets 
																						and
															string  should  have  at  least  one  uppercase  alphabet
'''


#26
# islower()  method  demo  program  (Home  work)
# print('hyD' . islower()) #  False
# print('hyd' . islower())  #  True
# print('9247' . islower())   #   False
# print('rama  rao' . islower()) # True
# print('+-$' . islower())  # False
# print('hyd+-$' . islower()) # True
# print('abc123' . islower())  # True
# print('' . islower())   # False
# print('a2#' . islower()) # True

'''
islower()  method
---------------------
1) When  does  the  method  return  False ?  --->  When  string  has  at  least  one  uppercase  alphabet
																								(or)
																			  When  string  does  not  have  lowercase  alphabets  

2) When  does  it  return  True ?  --->  When  string  does  not  have  uppercase  alphabets
																						and
															 string  should  have  at  least  one  lowercase  alphabet

3) What  is  the  difference  between  upper() , lower()  and  isupper() , islower() ?  --->											
												upper() , lower()  are  conversion  methods  but  isupper() , islower()  are  conditional  
												methods  becoz  they  return  True  (or)  False
'''

#27
# isalnum()  method  demo  program  (Home  work)
# print('A7$g'  . isalnum())  #   False
# print('HYD' . isalnum())  #  True
# print('+-$' . isalnum())   #  False
# print('hyd' . isalnum())  # True
# print('hYd' . isalnum()) # True
# print('9247' . isalnum()) # True
# print('' . isalnum())  # False 
# print('A7g9'  . isalnum()) # True

'''
isalnum()  method
----------------------
1) When  does  it  return  False ?  --->  When  string  has  at  least  one  speical  character
																						(or)
															  when  string  does  not  have  alphabets  and  digits

2) When  does  it  return  True ?  --->  When  string  does  not  have  special  characters 
																			and
															  when  string  has  at  least  one  alphabet  (or)  digit																			

3) What  is  isalpha()  +  isdigit()  called ?  --->  isalnum()
'''


#28
# Find  outputs  (Home  work)
# a , b , c = 25 , 10.8 , 'Hyd'
# print('a  :  {}  \t  b  :  {}  \t  c  :  {}  '  .  format(a , b , c)) # a  :  25          b  :  10.8      c  :  Hyd s
# print('a  :  {0}  \t  b  :  {1}  \t  c  :  {2}  ' . format(a , b , c)) # a  :  25          b  :  10.8      c  :  Hyd
# print('a  :  {2}  \t  b  :  {1}  \t  c  :  {0}  ' . format(a , b , c)) # a  :  Hyd         b  :  10.8      c  :  25 
# print('a  :  {2}  \t  b  :  {2}  \t  c  :  {2}  ' . format(a , b , c)) # a  :  Hyd         b  :  Hyd       c  :  Hyd
# print('a  :  {x}  \t  b  :  {y}  \t  c  :  {z}  ' . format(x = a , y = b , z = c)) # a  :  25          b  :  10.8      c  :  Hyd 
# print('a  :  {x}  \t  b  :  {y}  \t  c  :  {z}  ' . format(z = a , y = b , x = c)) # a  :  Hyd         b  :  10.8      c  :  25  
# print('a  :  {z}  \t  b  :  {z}  \t  c  :  {z}  ' . format(z = a , y = b , x = c))  # a  :  25          b  :  25        c  :  25  

'''
What  are  0 , 1 , 2  called ?  --->  Indexes  of  arguments  in  format()  method
'''


#29
'''
Write  a  program  to  determine  user  input  is  alphabet , digit , white space  or  special  character

1) What  are  the  three  outputs  if  input  is  'A' ?  ---> Alphanumeric  character , Alphabet character , Upper case  alphabet

2) What  are  the  three  outputs  if  input  is  'a' ?  ---> Alphanumeric  character , Alphabet character , lower case  alphabet

3) What  are  the  two  outputs  if  input  is  '7' ?  ---> Alphanumeric  character , digit  character

4) What  is  the  output  if  input  is  '$' ?  ---> Special  character

5) What  is  the  output  if  input  is  <spacebar> ?  ---> White  space

6) What  is  the  output  if  input  is  <tab>  key ?  ---> White  space

7) What  is  the  output  if  input   is   <enter>   key ?  ---> White  space
'''
# def determine(a):
#     op = ['Alphanumeric  character' , 'Alphabet character' , 'Upper case  alphabet', 'lower case  alphabet', 'digit  character', 
#           'Special  character', 'White  space']

#     if a.isupper():
#         return op[0], op[1], op[2]
#     elif a.islower():
#         return op[0], op[1], op[3]
#     elif a.isdigit():
#         return op[0], op[4]
#     elif a.isspace() or a=='':
#         return op[6]
#     else:
#         return op[5]

# a = input("Enter element: ")
# print(determine(a))


#30
'''
Write  a  function  to  reverse  a  string  without  slice

1) Let  input  be   Hyd
    What  is  the  output ?  --->  dyH

2)   H       y      d
      -3     -2     -1

      i       a[-i]            b
    ---------------------------------------
                                ''
     1        'd'             '' + 'd' = 'd'								
     
	 2       'y'             'd' + 'y' = 'dy'								
	 
	 3       'H'             'dy' + 'H' = 'dyH'								
  ---------------------------------------------
# '''
# def  reverse(a):
# 	How  to  return  reverse  string
# # End  of  the  function	
# How  to  read  a  string
# How  to  call  reverse()  function
# How  to  print  the  result
# def reverse(s):
#     reverse_str = ''
#     for i in range(1, len(s)+1):
#         reverse_str += s[-i]
#     return reverse_str
# s = input("Enter String: ")
# print(reverse(s))


#31
'''
Write  a  program  to  reverse  each  word  of  the  sentence

1) Let  input  be  Hyd  is  green  city
    What  is  the  output ?  ---> dyH si neerg ytic

2) Hint: Use  for  each  loop  and  also  slice
'''
# def  rev_each_word(a):
# 	How  to  return  reverse  of  each  word  in  the  string
# # End  of  the  function	
# How  to  read  a  sententce
# How  to  call  reverse_each_word()  function
# How  to  print  the  result
# def rev_each_word(s):
#     rev_wrd = ''
#     for word in s.split():
#         rev_wrd += word[::-1] + ' '
#     return rev_wrd
# s = input("Enter String: ")
# print(rev_each_word(s))


#32
'''
Write  a  program  to  sort  string  in  alphabetical  order

Let  input  be  RAJESH
What  is  the  output ?  ---> AEHJRS
'''
# def  sort(???):
# 	How  to  return  sorted  string
# # End  of  the  function
# How  to  read  a  string
# How  to  call  sort()  function
# How  to  print  the  result
# def sort(s):
#     return ''.join(sorted(s))
# s = input("Enter the string: ")
# print(sort(s))


#33
'''
Write  a  program  to  sort  string  such  that  alphabets  in  alphabetical  order  and  digits  in  ascending  order

Let  input  be  Z9K3PA7D51
What  is  the  output ?  ---> ADKPZ13579

1)What  is  the  result  after  input  is  sorted ?  --->  '13579ADKPZ'

2) alpha = '' + 'A' + 'D' + 'K' + 'P' + 'Z'
    digit = '' + '1' + '3' + '5' + '7' + '9'

3) What  is  the  result  after  alpha  and  digit  are  concatenated ?  ---> 'ADKPZ13579'
'''
# def  alpha_digit(a):
# 		How  to  return  the  result
# # End  of the  function	
# How  to  read   string
# How  to  call  alpha_digit()  function
# How  to  print  the  result

# def alpha_digit(a):
#     a = ''.join(sorted(a))
#     alpha = ''
#     digit = ''
#     for ele in a:
#         if ele.isalpha():
#             alpha += ele
#         elif ele.isdigit():
#             digit += ele

#     return alpha+digit

# s = input("Enter string: ")
# print(alpha_digit(s))


#34
# isdigit()  method  demo  program  (Home  work)
print('9247' . isdigit())  #   True
print('92a47' . isdigit()) # False
print('92$47' . isdigit())  #  False
print('Hyd' . isdigit()) # False
print('+-$' . isdigit())  # False
print('A2#' . isdigit())  # False
print('' . isdigit())    #  False
print(' ' . isdigit())  # False
# print(9247 . isdigit()) # Error


'''
isdigit()  method
--------------------
1) When  does  the  method  return  True  ?  --->  When  every  character  of  the  string  is  a  digit

2) When  does  it  return  False ?  --->  When  string   has  at  least  one  alphabet  (or) special  character
																		   (or)
															  when  string  does  not  have  digits 
'''

