# # 1
# #  Find  outputs (Home  work)
# class  Date:
# 	pass
# # End of the class
# a =  Date()
# a . dd = 15
# a . mm = 8
# a . yy = 1947
# print(a) # prints type and address



# # 2
# #  Find  outputs (Home  work)
# class   c1:
# 	def  __str__(self):
# 			return  '25'
# class   c2:
# 	def  __str__(self):
# 			return   35
# class   c3:
# 	def  __str__(self):
# 			print('Hyd') # hyd
# class   c4:
# 	def  __str__(self , x):
# 			return   F'{x}'
# #end of the class
# a = c1()
# b = c2()
# c = c3()
# d = c4()
# print(a) # 25
# # print(b) # throws error as __str__ returns only str
# # print(c) # throws error as it is returning a none type
# # print(d) # error as its expecting a one positional argument
# print(b . __str__()) # 35
# print(c . __str__()) # None
# print(d . __str__(50)) # 50


# #3
# # Find  outputs  (Home  work)
# class  date:
# 	def   disp(self):
# 		print('dd : ' , self . dd) # 15
# 		print('mm : ' , self . mm) # 8
# 		print('yy : ' , self . yy) # 1947
# 	def  __str__(self):
# 		return  F'{self . dd}-{self . mm}-{self . yy}'		
# #end of the class
# a = date()
# a . dd = 15
# a . mm = 8
# a . yy = 1947
# a . disp()
# print(a)  #  15-8-1947
# print(a . __str__())  # 15-8-1947
# print(a . __dict__) # {'dd': 15, 'mm': 8, 'yy': 1947}


#4
'''
Write  a  program  to  determine  total , average  and  grade  of  a  student
Inputs  are  Roll Number , Stud  Name , Marks  of  3  subjects  and  Gender
'''
# class   Student:
# 	def   get(self):
# 		How  to  read  roll  number  
# 		How  to  read  student  name  
# 		How  to  read  gender  
# 		How  to  read  marks  of  3  subjects
# 	def   compute(self):
# 		How  to  calculate  total  marks
# 		How  to  calculate  average  marks
# 		if  At  least  one  subject  is  below  40:
# 				How  to  initilaize  grade  to  'Fail'
# 		elif  average  is  above  >= 70%:
# 				How  to  initilaize  grade  to  'Distinction'
# 		elif  average  is  above  >= 60%:
# 				How  to  initilaize  grade  to  'First  class'
# 		elif  average  is  above  >= 50%:
# 				How  to  initilaize  grade  to  'Second  class'
# 		else:
# 				How  to  initilaize  grade  to  'Third  class'
# 	def  disp(self):
# 		print('Roll  Number  :  ' ,   ???)
# 		print('Student  Name  :  ' , ???)
# 		print('Gender  :  ' ,  ???)
# 		print('Total  Marks  :  ' , ???)
# 		print('Average  :  ' , ???)
# 		print('Grade  :  ' , ???)
# 	def   __str__(self):
# 		return  All  the   values  of  object  in  the  form  of  string
# #End  of  the  class
# How  to  create  Student  class  object
# How  to  read  inputs  into  object
# How  to  store  results  in  object
# How  to  print  object  with  disp()  method
# How  to  print  object  with  __str__()  method
class Student:
    def get(self):
        self.rno = int(input("Enter Roll Number:"))
        self.sname = input("Enter Student's name: ")
        self.gender = input("Enter Student's gender: ")
        self.m = []
        for i in range(3):
            marks = int(input(f"Enter subject {i+1}: "))
            self.m.append(marks)

    def compute(self):
        self.tot = sum(self.m) 
        self.avg = self.tot/3
        if min(self.m) < 40:
            self.grade = "Fail"
        elif self.avg > 70:
            self.grade = "Dintinction"
        elif self.avg >= 60:
            self.grade = "First Class"
        elif self.avg >= 50:
            self.grade = "Second Class"

    def disp(self):
        print("Roll Number: ", self.rno)
        print("Student Name: ", self.sname)
        print("Gender: ", self.gender)
        print("Total Marks: ", self.tot)
        print("Average: ", self.avg)
        print("Grade: ", self.grade)

    def __str__(self):
        return f"{self.rno}  {self.sname}  {self.gender}  {self.tot}  {self.avg}  {self.grade}"
    
if __name__ == "__main__":
    s = Student()
    s.get()
    s.compute()
    s.disp()
    print(s)