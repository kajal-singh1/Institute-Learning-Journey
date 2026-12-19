#1
# Find  outputs (Home  work)
a = 0O6247
print(a) # decimal equivalent 6*512+2*64+4*8+7*1 => 3239
print(type(a)) # <class 'int'>
print(id(a))  # its address Eg: 2540482043760
b = 0o6247 
print(id(b)) # its address 2540482043760
print(b) # (6*8^3)+(2*8^2)+(4*8^1)+(7*8^0) => 3239
c = 3239
print(c) # 3239
print(id(c)) # its address 2540482043760
print(0o9248) # Error bcoz of 9 and 8

#2
# Find  outputs  (Home  work)
a = 0XA7B9
print(a) # (10*16^3)+(7*16^2)+(11*16^1)+(9*16^0) => 42937
print(type(a)) # <class 'int'>
b = 0xBEEF
print(b) # (11*16^3)+(14*16^2)+(14*16^1)+(15*16^0) => 48879
# print(A7B9)  # Error 
print('A7B9') #  A7B9
# print(0XBEER) # R can't be present in the oct
# print(0XHYD) # H AND Y both not there in oct
# print(0xA7G9B) # G not there in  oct

#3
# Find outputs (Home  work)
a = 9248
print(a) # 9248
print(type(a)) # <class 'int'>


#4
#  Find  outputs  (Home  work)
a = "Rama Rao"
print(a) # Rama Rao
print(type(a)) # <class 'str'>
print(id(a)) # object address 2093777731184
b = 'Hyd'
print(b) # Hyd
c = '''Hyd is green city.
Hyd is hitec city.
Hyd is beautiful city.'''
print(c) #Hyd is green city.
        # Hyd is hitec city.
        # Hyd is beautiful city.


#5
# Index   demo  program  (Home  work)
a = 'Hyd'
print(a[0]) # print(How  to  print  'H'  of  object  'a') 
print(a[1]) # print(How  to  print  'y'  of  object  'a') 
print(a[2]) # print(How  to  print  'd'  of  object  'a')
# print(a[3]) # error 
print(a[-1]) # How  to  print  'd'  of  object  'a'
print(a[-2]) # How  to  print  'y'  of  object  'a'
print(a[-3]) # How  to  print  'H'  of  object  'a'
# print(a[-4]) # Error
print(a[0] ==  a[-3]) # True
# a[2] = 'c' # Error 
# print(25[0]) # Error 
print('25'[0]) # 2 
# print(True[1]) # error
print('True'[1]) # r

#6
#Find  outputs  (Home work)
a = 'Hyd'
print(a * 3) # HydHydHyd
print(a * 2) # HydHyd
print(a * 1) # Hyd
print(a * 0) # ntgs print
print(a * -1) #  ntgs print
print(25 * 3) # 75
print('25' * 3) # 252525
# print('25' * 4.0) # error
print(3 * 'Hyd') # 'HydHydHyd'
print('25' * True) # 25

#7
'''
Tricky  program

Find  outputs  (Home work)
'''
a = 'Hyd'
print(a , id(a)) # Hyd, address=2333154023408
a = a * 3  #  Is  it  valid, valid
print(a , id(a)) #  HydHydHyd, address= 2333149478384

#8
# len()  function  (Home  work)
print(len('Hyd')) # 3
print(len('Rama Rao')) # 8
print(len('9247')) # 4
print(len('')) # 0
print(len(' ')) # 1
print(len(689)) # error 'int' has no len()

#9
#Find  outputs  (Home  work)
a = """"Hyd"""
print(a) # Hyd
print(len(a)) # 4
print(a[0]) # ""
# print("""Hyd"""")
b = """""Hyd"""
print(b) # ""Hyd
print(len(b)) # 5

#10
#Find  outputs  (Home  work)
a =  'A'
print(a[1]) #  Error indexing out of error
print(a[1:]) # Empty String

#11
#int()  function  demo  program
print(int(10.8))  #   10
print(int(True))  #  1
print(int(False)) # 0
print(int('25')) # 25
print(int('0075')) # 75
print(int(0B11010)) # 26
print(0B11010) # 26
print(int(0O6247)) # 6*512 + 2*64 + 4*8 + 7*1 => 3239
print(0O6247) # 6*512 + 2*64 + 4*8 + 7*1 => 3239
print(int(0XA7B9)) # 10*16^3 + 7*16^2 + 11*16^1 + 9*16^0 => 42937
print(0XA7B9) #10*16^3 + 7*16^2 + 11*16^1 + 9*16^0 => 42937
# print(int(3 + 4j)) # Error only real or string can be converted into numbers
# print(int('25.4')) # Error 
print(int('Ten')) # Error

#12
#float()  function  demo  program
print(float(25))  #  25.0
print(float(True)) # 1.0
print(float(False)) # 0.0
print(float('92')) # 92.0
print(float('36.4')) # 36.4
print(float('0075'))  #  75.0
print(float(0B1010101)) # 1*2^6 + 0*2^5 + 1*2^4 + 0*2^3 + 1*2^2 + 0*2^1 + 1*2^0 => 85.0
print(float(0O6247)) # 6*512 + 2*64 + 4*8 + 7*1 => 3239.0
print(float(0XA7B9)) # 10*16^3 + 7*16^2 + 11*16^1 + 9*16^0 => 42937.0
# print(float(3 + 4j)) # Error 
print(float('Ten')) # Error

#13
# complex()  function  demo  program
print(complex(3 , 4)) # (3+4j)
print(complex(0 , 4)) # 4j
print(complex(3)) # (3+0j)
print(complex(3.8 , 4.6)) # (3.8 + 4.5j)
print(complex(3.8)) # (3.8j + 0j)
print(complex(3 , 4.5)) # (3+4.5j)
print(complex(True , False)) # (1+0j)
print(complex(True)) # (1+0j)
print(complex(False)) # 0j
print(complex(True , 4)) # (1 + 4j)
print(complex('3')) # (3+0j)
print(complex('3.8')) # (3.8+0j)
# print(complex(3 , '4'))  # error 2nd arg cant be str
# print(complex('3' , 4))  # error if 1st arg is string then 2nd arg cant be taken
# print(complex('3' , '4'))  # error if

# 14
# bool()  function  demo  program
print(bool(0))  # False 
print(bool(10)) # True 
print(bool(-25)) # True 
print(bool(0.0)) # False 
print(bool(0.1))  #  True
print(bool(0 + 0j)) # False
print(bool(10 + 20j)) # True
print(bool(-15j)) # True
print(bool('False'))  #  True
print(bool('')) # False
print(bool('Hyd')) # True 
print(bool(' ')) # True
print(bool('True')) # True


'''
# bool()  function
# ------------------
# 1) What  does  bool(x)  do  ?  ---> Converts  object  'x'  to  True / False

# 2) Is  0  True  (or)  False ? ---> False
#     What  about  non-zero ?  ---> True

# 3) Is  ''(i.e.  Empty  string)  True  (or) False ?  ---> False
#     What  about  non-empty  string ?  --->	 True

# 4) When  is  x + yj  treated  as  False ?  ---> When  both  'x'  and  'y'  are  zeroes => False
#      When  is  x + yj  treated  as  True ?  --->  When  either  'x'  is   non-zero  (or)  'y'  is  non-zero => True
# '''

#15
# str()  function  demo  program
print(str(25))    #  '25'
print(str(10.8)) # '10.8'
print(str(3 + 4j)) # '(3+4j)'
print(str(True)) # True
print(str(False)) # False
print(str(None)) # None

#16
#hex()  function  demo  program
print(hex(25))  # 2*16^1 + 9*16*0 => 0x19
print(hex(0B10101111010111)) # 0010 1011 1101 0111 => 2 11 13 7 => 0x2ad7
print(hex(0O6247)) # 110 010 100 111 => 1101 1010 0111 => 12+10+7 => 0xca7

#17
#Find  outputs    (Home  work)
a = range(10 , 50 , 5)
print(type(a)) # range
print(a) # range(10,50,5)
print(*a) # 10 15 20 25 30 35 40 45
print(id(a)) # its address 2141566065408
print(len(a)) # 8
print(*a[2 : 7] , sep = ' , ') # 20 , 25 , 30 , 35 , 40 
print(*a[ : : -1]) # 45 40 35 30 25 20 15 10
# a[4] = 32 # Error
print(a * 2) # Error

#18
# Find  outputs  (Home  work)
a = range(10 , 20)
print(*a , sep = ',') # 10,11,12,13,14,15,16,17,18,19
b = range(5)
print(*b) #0 1 2 3 4
c = range(10 , 1 , -1)
print(*c , sep = '...') # 10...9...8...7...6...5...4...3...2
d = range(-10 , 0)
print(*d) # empty str 
e = range(-10)
print(*e) # emtpy str 
f = range(2 , 2) 
print(*f) # empty string 
# g = range(10 , 11 , 0.1) # error 
h = range('A' , 'F') # error


#19
# Find  outputs  (Home  work)
r = range(10 ,  17 , 3)
a , b , c = r  
print(a , b , c) # 10, 13, 16
r = range(3)   
# x , y = r   # Error
# p , q  , r , s = r # Error 
# a , b , c = *r   # Error 
m = r  # 0 1
print(id(r)) # its address 2537412814160
print(id(m)) # its address 2537412814160

#20
# Find  outputs
a = 'Sankar Dayal Sarma'
print(a[7 : 12]) # Dayal
print(a[7 : ]) # Dayal Sarma
print(a[ : 6]) # Sankar
print(a[ : ])  #  a[0 : 18 : 1]  --->  String  from  indexes  0  to  17  in  steps  of  1  i.e. Sankar Dayal Sarma
print(a[:  : ]) # a[0 : 18 : 1]  --->  String  from  indexes  0  to  17  in  steps  of  1  i.e. Sankar Dayal Sarma
print(a[1 : 10 : 2]) # String  from  indexes  1  to  16  in  steps  of  1  i.e. akrDy
print(a[0 : : 2]) # String  from  indexes  0  to  17  in  steps  of  2  i.e. Sna aa am
print(a[1 : : 2]) # String  from  indexes  1  to  17  in  steps  of  1  i.e. akrDylSra
print(a[-5 : -1])  # String  from  indexes  -5  to  -1  in  steps  of  -1  i.e.  Sarm
print(a[::-1]) # [-1 : -19 : -1]  ---> String  from  indexes  -1  to  18  in  steps  of  -1  i.e.amraS layaD raknaS 
print(a[-1:-5:-1]) # String  from  indexes  -1  to  -4  in  steps  of  -1  i.e. amra
print(a[ : : -2]) #  a[-1 : -19 : -2]  --->  String  from  indexes  -1  to   -18  in  steps  of  -2   i.e. arSlyDrka
print(a[3 : -3]) # [0 : 18 : 1]  ---> String  from  indexes  3  to  -2  in  steps  of  2 i.e. kar Dayal Sa
print(a[2 : -5]) # [2 : -5 : 1]  ---> String  from  indexes  2  to  -4  in  steps  of  1 i.e. nkar Dayal Sa
print(a[-1:-5]) # prints empty string
print(a[3 : 3]) # prints empty string

# 21
print(hex(25))
print(hex(0b10101111010111))
print(hex(0o6247))