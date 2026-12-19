'''
Let  input  be  ['Swathi' , 'King' , 'Anand' , 'Srinivas' , 'Zebra' , 'Amar' ]

Output : [['Swathi' , 'Srinivas'] , ['Anand' , 'Amar'] , ['Zebra'] , ['King']]

1) Do  not  sort  the  lists

2) What  is  list  b ?  --->   First  char  of  each  string  in  input  list  without  duplicates

3) What  does  list  'b'  finally  have ?  --->  ['S' , 'K' , 'A' , 'Z']
    
4) c = []

5) Iteartion  1 :  d  = ['Swathi' , 'Srinivas']
                           c =  [['Swathi' , 'Srinivas']]

6) Iteartion  2 :  d  =  ['King']
                           c =  [['Swathi' , 'Srinivas'] , ['King']]

7) Iteartion  3 :  d  =  ['Anand' , 'Amar']
                           c =   [['Swathi' , 'Srinivas'] , ['King'] , ['Anand' , 'Amar']]

8) Iteartion  4 :  d  =  ['Zebra']
                           c =   [['Swathi' , 'Srinivas'] , ['King'] , ['Anand' , 'Amar'] , ['Zebra']]
'''
# def   nested_list(a):
# 	How  to  obtain  list  of  first  char  in  each  string  of  list  'a'  without  duplicates
# 	How  to  create  an  empty  list  'c'
# 	How  to  store  results  in  list  'c'
# 	How  to  return  list  'c'
# # End  of  the  function	
# a = eval(input('Enter  list  of  strings :  '))	
# print('Result : ' , ???)
# def nested_list(a):
#     b = []
#     c = []
#     for x in a:
#         if x[0] not in b:
#             b += x[0]
#     for i in range(len(b)):
#         d = []
#         for j in range(len(a)):
#             if a[j].startswith(b[i]):
#                 d.append(a[j])
#         c.append(d)
       
#     return c
# a = eval(input('Enter  list  of  strings :  '))	
# print('Result : ' ,nested_list(a) )


# a = ['Swathi' , 'King' , 'Anand' , 'Srinivas' , 'Zebra' , 'Amar' ]
# b = []
# c = []

# for x in a:
#         if x[0] not in b:
#             b += x[0]
# for i in range(len(b)):
#         d = []
#         for j in range(len(a)):
#             if a[j].startswith(b[i]):
#                 d.append(a[j])
#         c.append(d)
#         print(d)
# print(c)   / 
#         #

#2
'''
Write  a  function  to  return  transpose  of  a  matrix
  
1) Let  input  be  [[10 , 20 ,  30] , [40 , 50 , 60]]
	What  is  the  output  ?  --->  [[10 , 40] , [20 , 50] , [30 , 60]]	
		
2) Initilaization
    --------------
	b = []	      
	row = []

3)  Itertaion    Inner  List                   row                                      List         
     -------------------------------------------------------------------------------------------------------------
	      1  	          [10 , 20 , 30]             [10]                            [[20 ,  30] , [40 , 50 , 60]]
	    
         2               [40 , 50 , 60]            [10 , 40]                     [[20 ,  30] , [50 , 60]]				         								
        
		What  is  list  'b'  after  1st  iteration  of  outer  loop ?  --->  [[10 , 40]]         						  
        What  is  list  row  after  1st  iteration  of  outer  loop ?  --->  []
        
		 1                [20 , 30]                   [20]                            [[30] , [50 , 60]]	    
		 2               [50 , 60]                    [20 , 50]                     [[30] , [60]]				         								
        What  is  list  'b'  after  2nd  iteration  of  outer  loop ?  --->  [[10 , 40] , [20 , 50]]
        What  is  list  row  after  2nd  iteration  of  outer  loop ?  ---> []
		
		 1                    [30]                       [30]                             [[] , [60]]	    
		 2                   [60]                        [30 , 60]                      [[] , []]				         								
        What  is  list  'b'  after  3rd  iteration  of  outer  loop ?  --->  [[10 , 40] , [20 , 50] , [30 , 60]]        						  
        What  is  list  row  after  3rd  iteration  of  outer  loop ?  --->  []

4) How  long  is  the  procedure  continues ?  --->  Until  1st  inner  list  is  empty
'''
# def  transpose(a):  
# 	How  to  create  an  empty  list  'b'
# 	How  to  store  transponse  results  in  list  'b'
# 	How  to  return  transponse  	
# # End  of  the  function
# a = eval(input("Enter  a  matrix : "))  
# How  to  call  transpose()  function
# How  to  print  transpose  matrix

lst = [[10 , 20 ,  30] , [40 , 50 , 60]]
b = []	      

for i in range(len(lst[0])):
    row = []
    for j in range(len(lst)):
        row.append(lst[j][i])
    b.append(row)
print(b)


    