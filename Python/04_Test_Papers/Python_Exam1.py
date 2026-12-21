# 1) Write  a  program to create a list  of  five product names. 
# Accept a product name from the user.  
#  Check whether the entered product is available (or)  not.
# Display the total number of products. 
# Eg:   Input : ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Printer']  
# Print True  if  user  input  is  Mouse  and
# print  False  if  user  input  is  Mobile 
# Also  print  Total  number  of  products: 5 

list_prod = eval(input("Enter the list of products: "))
prod_name = input("Enter product name: ")

if prod_name in list_prod:
    print(True)
else:
    print(False)
print(f"Total number of products: {len(list_prod)}" )


# 2) Write  a  program to accept  customer's account balance and withdrawal amount.
# First check whether the withdrawal amount is greater than zero.
# Then check whether sufficient balance is available.  
# If sufficient balance is available,
# subtract the withdrawal amount and display a successful withdrawal message  with the remaining balance.
#  If the balance is insufficient or the amount is invalid, display an appropriate message. 
#  Eg1:  Inputs:  Enter Account Balance: 10000      
#  Enter Withdrawal Amount: 3000        
#  Outputs: Withdrawal Successful!      
#  Remaining Balance: Rs. 7000     
#  Eg2:  Inputs:        Enter Account Balance: 5000  
#  Enter Withdrawal Amount: 8000              
#  Output: Insufficient Balance!     
bal = float(input("Enter Account Balance: "))
withdrawal = float(input("Enter Withdrawal Amount: "))

if withdrawal > 0 and bal >= withdrawal:
    Remaining = bal - withdrawal
    print("Withdrawal Successful!")
    print(f"Remaining Balance:{Remaining}")
else:
    print("Insufficient Balance! ")


 
#  3) Write a program to accept the electricity units consumed by a household 
#  and identify its consumption category using these conditions:
#  Below 100 units: Low Consumption.    
#  100 to 300 units (inclusive): Medium Consumption. 
#  301 to 500 units (inclusive): High Consumption.     
#  Above 500 units: Very High Consumption.      
#  Eg:  Enter Electricity Units: 350     
#  Consumption Category: High Consumption 

units = float(input("Enter Electricity Units: "))
if units < 100:
    print("Low Consumption")
elif units >= 100 and units <= 300:
    print("Medium Consumption")
elif units > 300 and units < 500:
    print("High Consumption")
elif units > 500:
    print("Very High Consumption")
else:
    print("Invalid Input")


#  4) Write a program to create a simple login system.
#  Store a predefined username and password in two variables. 
#  Accept a username and password from the user.       
#  Check whether both entered values match the stored values.      
#  If both are correct, display “Login Successful” and a welcome message.      
#  Otherwise, display “Invalid Username or Password”.      
#  Eg1: Inputs:              Enter Username: sssdp    
#  Enter Password:  sairam       
#  Outputs:       Login Successful!              
#  Welcome to Python Application.      
#  Eg2: Inputs:       Enter Username:  admin             
#  Enter Password:  hyd             
#  Output:  Invalid Username or Password!     

username, password = 'sssdp', 'sairam'

user = input("Enter username: ")
pw = input("Enter password ")

if username == user and password == pw:
    print("Login Successful!")
    print("Welcome to Python Application.")
else:
    print("Invalid Username or Password!")