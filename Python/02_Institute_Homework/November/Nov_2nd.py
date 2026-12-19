#1
#  float  object  demo  program (Home  work)
a = 10.8
print(a) # 10.8
print(type(a)) # class 'flaot'
print(id(a))  #its address
a = 25.
print(a) #25.0
print(type(a))# class'flaot'
a = .689
print(a)#0.689
a = 3.4E2
print(a)#3.4*10**2=>340.0
print(type(a)) #flaot
a = 9.62e-2
print(a) # 9.62*10**-2=>0.0962
# print(9.8.2) #eRROR

#2
# complex object demo program
a = 3 + 4j
print(a) #3+4j
print(type(a)) #complex
print(id(a)) #its address
print(a . real) #3.0
print(a . imag)#4.0
print(type(a . real))#float
print(type(a . imag))#float


#  3 
# Find outputs (Home work)
a = 6j
print(a) #6j if there is not real part then there wont be any wrapping up in the parantheses
print(type(a)) #complex
print(a . real) #0.0
print(a . imag) #6.0
# print(5 + j6)  #error
# print(3 + 4i) #error
# print(4 + j) #error
print(4 + 1j) #(4+1j)
print(4 + 0j) #(4+0j)

#4
#  bool object demo program  (Home  work)
a = True
print(a) # True
print(type(a)) # class 'bool'
print(id(a)) # its address
a = False
print(a) # False
print(type(a)) # class 'bool'
print(True + True) # 2
print(True + False) # 0
print(False + True) # 1
print(False + False) # 0
print(True + True + True) # 3
print(25 + 10.8 + True) # 36.8
print(True > False)  # True
print(True) # True
print(False) # False
# print(true) # Error
# print(false) # Error