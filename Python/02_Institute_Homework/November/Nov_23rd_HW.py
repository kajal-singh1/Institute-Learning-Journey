#1
'''
Write  a  program  to  return  list  of  all   prime  numbers  between  2  and  n.
Also  print  number  of  prime  numbers  between  2  and  n.

What  are  the  outputs  if  input  is  10  ?  --->  Prime   numbers : [2 , 3 , 5 , 7]												
																		   Number  of   prime  numbers : 4
																		  
Hint: Import  prime()  function  defined  in  prog4a  but  do  not  rewrite
'''
# def  all_prime_numbers(n):	
# 	How  to  append  all  the  prime  numbers  to  a  list 
# 	How  to  return  list  of  prime  numbers
# # End  of  the  function
# How  to  read  input
# How  to  call  all_prime_numbers()  function
# How  to  print  list  of  all  prime  numbers
# How  to  print  number  of  prime  numbers

from Nov_21st_HW import is_prime
prime = []

def  all_prime_numbers(n):
    count = 0
    num = 2

    while count < n:

        if is_prime(num):
            # print(num, end=" ")
            prime.append(num)
            count += 1

        num += 1

n = int(input("Enter how many prime numbers: "))
all_prime_numbers(n)

print(f"Prime numbers :{prime}")
print(f"Number of  prime  numbers : {len(prime)}")