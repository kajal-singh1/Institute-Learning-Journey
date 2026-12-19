# 1) Write  a  function  to  determine  sum  of  the  digits  of  the  number  repeatedly  until  single  digit  number  is  obtained
#      Input :  199
#      Output :  1  becoz  sod(199) = 19 , sod(19) = 10 , sod(10) = 1
#      Output  of  each  function  call  to  sod()  is  input  to  next  function  call  of  sod()
#      Hint:  Reuse  sod()  function  defined  in  earlier  programs  but  do  not  rewrite

# def sod(n):
#     total = 0
#     for i in str(n):
#         total += int(i)
#     return total

# n = input("Enter the number: ")

# while int(n) >= 10:
#     n =  sod(n)

# print(f"Sum: {n}")


#2
# def palindrome(n):

#     if n == n[::-1]:
#         return True
#     return False

# n = input("Enter the number: ")
# if palindrome(n):
#     print("Palindrome")
# else:
    # print("Not a palindrome")

# n = '121'

# if n == n[::-1]:
#     print("Palindrome")
# else:
#     print("Not a palindrome")

#3
# def perfect(n):
#     total = 0
#     for i in range(1, n):
#         if n % i == 0:
#             total += i

#     return n == total

# if __name__ == "__main__":       
#     n = int(input("Enter the number: "))
#     if perfect(n):
#         print("Perfect")
#     else:
#         print("Not a Perfect")

#4
# from Nov_28th_HW import perfect

# def perfect_num(n):
#     count = 0
#     numbers = []
#     for i in range(1, n+1):
#         if perfect(i):
#             count += 1
#             numbers.append(i)
#     return (numbers,count)

# n = int(input("Enter the number: "))
# numbers, count = perfect_num(n)
# print(f"Number of perfect number : {numbers} and count: {count}")


#5
# def armstrong(n):
#     total = 0
#     text = str(n)
#     count = len(text)

#     for x in text:
#         power = int(x) ** count
#         total += power

#     return int(n) == total

# if __name__ == "__main__":
#     n = input("Enter the number: ")
#     if armstrong(n):
#         print("Armstrong Number")
#     else:
#         print("Not an armstrong number")


#6
# def num_armstrong(n):
#     count = 0
#     numbers = []
#     for i in range(1, n+1):
#         if armstrong(i):
#             count += 1
#             numbers.append(i)
#     return numbers, count

# n = int(input("Enter the number: "))
# numbers , count = num_armstrong(n)
# print("Number of armstrong number: ", numbers)
# print("Total count: ", count)


#7
# def perfect_square(n):

#     return n >= 0 and int(n ** 0.5)**2 == n

# n = int(input("Enter the number: "))
# if perfect_square(n):
#     print("Perfect Square")
# else:
#     print("Not a perfect Square")


#8
# def gcd(a,b):
#     while b != 0:
#         a,b = b, a%b
#     return a

# a, b = eval(input("Enter a,b values seperated by comma: "))
# result = gcd(a, b)
# print("Gcd:", result)

# def lcm(x, y):
#     return x*y/gcd(x,y)
# x, y = eval(input("Enter x,y values seperated by comma: "))
# result = lcm(x, y)
# print("LCM:", result)

#9
# def fact(n):
#     fact = 1
#     for i in range(n):
#         fact *= (n-i)
#     return fact

# if __name__ == '__main__':
#     n = int(input("Enter the number: "))
#     result = fact(n)
#     print(result)

#10
# from Nov_28th_HW import fact

# def print_fact(n):
#     factorial_lst = []
#     for i in range(n+1):
#         factorial_lst.append(fact(i))
#     return  factorial_lst

# n = int(input("Enter the number: "))
# result = print_fact(n)
# for i in range(len(result)):
#     print(f"{i}! = {result[i]}")

# 11) Write  functions  for  ncr  and  npr
#      ncr  formula : n! / (r! * (n - r)!)
#      npr  formula : n! / (n - r)!
#      Hint:  Import  factorial()  function  defined  in  math  module
#      Inputs :   5  and  2
#      Outputs :  5 c 2 : 10
#                       5 p 2 : 20
import math
def ncr(n, r):
    return (math.factorial(n))//(math.factorial(r) * math.factorial(n-r))
    
def npr(n, r):
    return (math.factorial(n))// math.factorial(n-r)
if __name__ == '__main__':
    n, r = map(int, input("Enter values for n and r seperated by comma: ").split(','))
    print(f"{n} c {r}: {ncr(n,r)}")
    print(f"{n} p {r}: {ncr(n,r)}")

# 13) Write  a  function  for  sin  x
#       sin  x   formula  :  x  -  x ^ 3 / 3!  +  x ^ 5 / 5!   -   x ^ 7 / 7!   + - ......
      
#       Input : 30  degrees
#       Output :  sin(30) = 0.5
# import math
# def sin(n):
#     n = n * (math.pi/180)
#     sign = 1
#     result = 0
#     for i in range(1,30,2):
#         result += sign * math.pow(n, i) / math.factorial(i)
#         sign *= -1
#     return round(result,2)

# n = int(input("Enter the number: "))
# print(f"sin{n} = {sin(n)}")

# 14) Write  a  function  for  cos  x
#       cos  x  formula :  1  -  x ^ 2 / 2! + x ^ 4 / 4! - x ^ 6 / 6! +- ......
      
#       Input : 60  degrees
#       Output :  cos(60) = 0.5
# import math

# def cos(n):
#     sign = 1
#     result = 0
#     n = n * math.pi/180

#     for i in range(0, 20, 2):
#         result +=  sign * math.pow(n,i)/math.factorial(i)
#         sign *= -1
#     return round(result,2)

# n = int(input("Enter the number: "))
# print(f"cos{n} = {cos(n)}")

#15
# import math
# def e(n):
#     result = 0
#     for i in range(0, 20):
#         result += math.pow(n, i)/math.factorial(i)
#     return result

# n = int(input("Enter the number: "))
# print(e(n))  

#16

# def sot(n):
#     sum_terms = 1
#     sign = 1
#     for i in range(1, n):
#         sum_terms += sign * 1/(2*(i))
#         sign *= -1
#     return sum_terms

# n = int(input("Enter the number: "))
# print(sot(n))  


#17
# def dtb(n):
#     r = []
#     while n > 0 :
#         r.append(n%2)
#         n = n//2
#     r.reverse()
#     return ''.join(map(str, r))

# n = int(input("Enter the number: "))
# print(dtb(n))

#18
# def bin_deci(n):
#     decimal = 0
#     power = 0
#     while n > 0:
        
#         lst_digit = n%10
#         decimal += lst_digit * (2**power)
#         power += 1
#     return decimal

# n = int(input("Enter the number: "))
# print(bin_deci(n))

#22
#  def sqrt(n):
#     i = 0
#     while i*i < n:
#         i += 0.01
#     return round(i,2)

# n = float(input("Enter the number: "))
# print(sqrt(n))

#21
# def largest(a, b, c):
#     if a > b and a > c:
#         return a
#     elif b > c:
#         return b
#     else: 
#         return c
# def twice(a, b):
#     if a > b :
#         return a
#     else: 
#         return b

# a, b = list(map(int, input("Enter values: ").split(',')))
# print(twice(a,b))

#22
# def largest(a, b, c):
#     if twice(a,b)==a and twice(a,c)==a:
#         return a
#     elif twice(b,c)==b:
#         return b
#     else: 
#         return c

# a, b, c = list(map(int, input("Enter values: ").split(',')))
# print(largest(a,b,c))

#23
# def table(n):
#     for i in range(1, 11):
#         print(f"{n} * {i} = {n*i}")

# if __name__ == "__main__":
#     n = int(input("Enter value for n: "))
#     table(n)

#24
'''
Write  a  program  to  print  number  in  words
 
Let  input  be  123456789
What  is  the  output ?  --->  Tweleve  crores  thirty  four  lakhs  fifty  six  thousand  seven  hundred  eighty  nine
 
1) a = ['' , 'One' , 'Two' , 'Three' , 'Four' , 'Five' , 'Six' , 'Seven' , 'Eight' , 'Nine' , 'Ten' ,   'Eleven' , 'Twelve' ,
           'Thirteen' , 'Fourteen' , 'Fifteen' , 'Sixteen' , 'Seventeen' ,  'Eightteen' , 'Nineteen']
 
2) b = [''  , '' , 'Twenty' , 'Thirty' , 'Forty' , 'Fifty' , 'Sixty' , 'Seventy' , 'Eighty' , 'Ninety']
            0     1          2              3            4             5           6              7               8               9

3) s = ''
 
4) How  to  concatenate  92  in  words  to  global  variabe  's' ?  ---> b[92 // 10]  and  a[92 % 10]  = b[9]  and  a[2]
    How  to  concatenate  50  in  words  to  global  variabe  's' ?  --->  b[50 // 10]  and  a[50 % 10]  = b[5]  and  a[0]
 
5) How  to  concatenate  14  in  words  to  global  variabe  's' ?  --->  a[14]
    How  to  concatenate  4  in  words  to  global  variabe  's' ?  ---> a[4]
 
6) How  to  obtain  crores  part  of  123456789 ?  --->  123456789 // 10000000 = 12
    How  to  obtain  lakhs  part  of  123456789 ?  --->  123456789 // 100000 % 100 = 1234 % 100 = 34
    How  to  obtain  thousands  part  of  123456789 ?  --->  123456789 // 1000 % 100 = 123456 % 100 = 56
    How  to  obtain  hundreds  part  of  123456789 ?  --->  123456789 // 100 % 10  = 1234567 % 10 = 7
    How  to  obtain  last  two  digits  of  the  number ?  ---> 123456789 % 100 = 89
'''
# s = '' 
# def  words(n , units):	 
# 	How  to  concatenate  'n'  in  words  to  global  variable  's'
# 	How  to  concatenate  units  to  global  variable  's'
'''
1) words(92 , 'Crores')  
    What  is  concatenated  to  global  variable  's' ? ---> 	 
 
2) words(50 ,  'Lakhs')  
    What  is  concatenated  to  global  variable  's' ? --->
 
3) words(14 , 'Thousand')
    What  is  concatenated  to  global  variable  's' ? --->  
 
4) words(7 , 'Hundred') 
    What  is  concatenated  to  global  variable  's' ? --->  

5) words(0 , 'Crores')   
    What  is  concatenated  to  global  variable  's' ? --->  
'''
# a = ['' , 'One' , 'Two' , 'Three' , 'Four' , 'Five' , 'Six' , 'Seven' , 'Eight' , 'Nine' , 'Ten' , 'Eleven' , 'Twelve' , 
#        'Thirteen' , 'Fourteen' , 'Fifteen' , 'Sixteen' , 'Seventeen' , 'Eightteen' , 'Nineteen']
# b = ['' , '' , 'Twenty' , 'Thirty' , 'Forty' , 'Fifty' , 'Sixty' , 'Seventy' , 'Eighty' , 'Ninety']
# n = int(input('Enter any number (max : 999999999)  : '))  
# #    0    1         2              3            4             5            6                7            8               9
# How  to  call  words()  function  with  crores  part
# How  to  call  words()  function  with  lakhs  part
# How  to  call  words()  function  with  thousands  part
# How  to  call  words()  function  with  hundred  part
# How  to  call  words()  function  with  last  two   digits
# print(How  to  print  the  result)


#25
'''
Write  a  function  to  determine  sum  of  digits  of  the  number

What  is  the  sum  of  digits  for  9247 ?  --->  22
'''
# def sod(n):
#     total = 0
#     for i in str(n):
#         total += int(i)
#     return total

# n = input("Enter the number: ")


#26
'''
Write  a  function  to  test  a  string  is  palindrome  (or)  not

What  is  a  palindrome  string  ?  ---> Input  string  and  reverse  string  should  be  the  same
'''
# def  palin(???):
# 	return   true  when  string  is  palindrome  and  False  otherwise
'''	
1) palin('rama')  --->  false

2) palin('madam')  --->  true
'''
# def palindrome(n):

#     if n == n[::-1]:
#         return True
#     return False

# n = input("Enter the number: ")
# if palindrome(n):
#     print("Palindrome")
# else:
    # print("Not a palindrome")

# n = '121'

#27
# Write a function for string length without using len() function
# def length(???):
#     How to return string length without len() function
# # length('Hyd') --->
# How to read string
# How to print string length

def length(s):
    count = 0
    for ch in s:
        count += 1
    return count

s = input("Enter a string: ")
print("Length of the string:", length(s))

# Sample Input:
# Hyd
# Output:
# Length of the string: 3


#28
'''
Write a program to print characters at even and odd indexes without slice

                             0      1      2      3     4     5     6      7
Let input be               R      a     m      a           R     a      o

odd =  '' + 'a' + 'a' + 'R' + 'o'
even = '' + 'R' + 'm' + ' ' + 'a'
'''

def even_odd(s):
    even = ''
    odd = ''

    for i in range(len(s)):
        if i % 2 == 0:
            even += s[i]
        else:
            odd += s[i]

    return even, odd

s = input("Enter a string: ")

even, odd = even_odd(s)

print("Characters at even indexes:", even)
print("Characters at odd indexes:", odd)

# Sample Input:
# Rama Rao
# Output:
# Characters at even indexes: Rm a
# Characters at odd indexes: aaRo


#29
'''
Input :    A   4   B   3   C   2   $   5
               0   1    2   3   4   5   6   7

Output :  AAAABBBCC$$$$$

1) What is the result of 'A' * 4 ? ---> 'AAAA'

2)  i        a[i]       a[i + 1]          out
   -------------------------------------------------------
                                               ''
    0        'A'         '4'               '' + 'A' * 4 = 'AAAA'

    2        'B'         '3'               'AAAA' + 'B' * 3 = 'AAAABBB'

    4        'C'         '2'               'AAAABBB' + 'C' * 2 = 'AAAABBBCC'

    6        '$'         '5'               'AAAABBBCC' + '$' * 5 = 'AAAABBBCC$$$$$'
   -------------------------------------------------------

What is the difference between a[i] and a[i + 1]?
a[i] is ith character of string
a[i + 1] is (i + 1)th character of string
'''

# def repeat(???):
#     return the result or message
# # End of the function
# How to read a string with alternate character and digit
# How to call repeat() function
# How to print the result

def repeat(s):
    out = ''

    for i in range(0, len(s), 2):
        out += s[i] * int(s[i + 1])

    return out

s = input("Enter alternate characters and digits: ")
print("Result:", repeat(s))

# Sample Input:
# A4B3C2$5
# Output:
# AAAABBBCC$$$$$


#30
'''
Write a function to remove duplicate characters of the string without using set

1) Let input be RAMA RAO
   What is the output? ---> RAM O

2) out = '' + 'R' = 'R' + 'A' = 'RA' + 'M' = 'RAM' + ' ' = 'RAM ' + 'O' = 'RAM O'

3) What should be done if the character is not in out object?
   ---> Concatenate the character to out object

4) What should be done if the character is already in out object?
   ---> Ignore the character

5) Hint: Use not in operator
'''

# def remove(???):
#     How to return string without duplicate characters
# # End of the function
# How to read a string
# How to call remove() function
# How to print the result

def remove(s):
    out = ''

    for ch in s:
        if ch not in out:
            out += ch

    return out

s = input("Enter a string: ")
print("String after removing duplicates:", remove(s))

# Sample Input:
# RAMA RAO
# Output:
# RAM O


#31
'''
Write three functions:

a) first_element() : Return first element of the list and None if list is empty

b) last_element() : Return last element of the list and None if list is empty

c) middle_list() : Return list of all elements except first and last elements,
                   return None if list is empty and
                   return empty list if list has two elements
'''

# def first_element(???):
#     How to return first element of the list and None if list is empty

# def last_element(???):
#     How to return last element of the list and None if list is empty

# def middle_list(???):
#     How to return list of all the elements except first and last elements,
#     return None if list is empty and
#     return empty list if list has two elements

# # End of the function
# How to read list
# How to call first_element() function
# How to call last_element() function
# How to call middle_list() function
# How to print the results

def first_element(a):
    if len(a) == 0:
        return None
    return a[0]

def last_element(a):
    if len(a) == 0:
        return None
    return a[-1]

def middle_list(a):
    if len(a) == 0:
        return None
    return a[1:-1]

a = list(map(int, input("Enter list elements separated by spaces: ").split()))

print("First element:", first_element(a))
print("Last element:", last_element(a))
print("Middle elements:", middle_list(a))

# Sample Input:
# 10 20 30 40 50
# Output:
# First element: 10
# Last element: 50
# Middle elements: [20, 30, 40]


#32
# Write a function which returns True if list has duplicate elements
# and False if all the elements are unique

# def has_duplicates(??):
#     return True if list has duplicate elements
#     and False if all the elements are unique
# # End of the function
# How to read list
# How to call has_duplicates() function
# How to print the result i.e. True / False

def has_duplicates(a):
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            if a[i] == a[j]:
                return True

    return False

a = list(map(int, input("Enter list elements separated by spaces: ").split()))

print(has_duplicates(a))

# Sample Input:
# 10 20 30 20 40
# Output:
# True

# Sample Input:
# 10 20 30 40
# Output:
# False


#33
'''
Write a program to print each digit of the number in words

Let input be 9247
What is the output? ---> Nine Two Four Seven
'''

# def words(str):
#     How to return each digit of number in words
# # End of the function
# How to read number
# How to call words() function
# How to print the result

def words(n):
    digit_words = (
        'Zero', 'One', 'Two', 'Three', 'Four',
        'Five', 'Six', 'Seven', 'Eight', 'Nine'
    )

    result = ''

    for digit in n:
        result += digit_words[int(digit)] + ' '

    return result.strip()

n = input("Enter a number: ")
print(words(n))

# Sample Input:
# 9247
# Output:
# Nine Two Four Seven


#34
'''
Write a function to print mathematical table of a number

Let input be 7,

What is the output?
7 * 1 = 7
7 * 2 = 14
7 * 3 = 21
.....
7 * 10 = 70
'''

# def table(???):
#     How to print first 10 rows of table
# # End of the function
# How to read table number
# How to print the table

def table(n):
    for i in range(1, 11):
        print(n, '*', i, '=', n * i)

n = int(input("Enter table number: "))
table(n)

# Sample Input:
# 7
# Output:
# 7 * 1 = 7
# 7 * 2 = 14
# 7 * 3 = 21
# 7 * 4 = 28
# 7 * 5 = 35
# 7 * 6 = 42
# 7 * 7 = 49
# 7 * 8 = 56
# 7 * 9 = 63
# 7 * 10 = 70