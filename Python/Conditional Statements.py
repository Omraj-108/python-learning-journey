# 1) If Condition

age = int(input("Enter your age : "))

if age >= 18:
    print ("You can Vote")
    print ("You can Drive")
    
else: 
    print ("You can't Vote")
    print ("You can't Drive")
  
    # 2) if else Statement
     
color = input("Enter Color : ")

if color == "red":
    print("Stop Here")
elif color == "Yellow" :
    print ("Look")
elif color == "Green" :
    print ("Go Ahead")
else:
    print ("Invalid Color")
    
    # 3) Example Question
    
    age = (input ("Enter your age : "))
    
    if age < 13:
        print ("He is a Child")
    elif age > 13 and age <18:
        print ("Teenager")
    else:
        print ("Adult")
        
        # 4) Check Username and Password
        
    username = input ("Enter Username")
password = input ("Enter Password")
        
if (username == "Admin" and password == "Pass") :
            print ("Login Sucessful")
elif (username != "Admin") :
            print ("Wrong Username")
else:
    print ("Wrong Password")
            
    # 5) N is the multiple of 5 or not
        
n = int (input ("Enter Number : ") )    
    
if (n % 5 == 0):
        print ("Multiple of 5")
else:
  print ("Not Multiple of 5")
  
#   6) Odd or Even Number:

n = int (input("Enter A Number : "))

if (n % 2 == 0):
    print ("Even Number")
else:
    print ("Odd Number")
    
    #  7) Nesting Statement (Statement in Statement)
    
username = input ("Enter Username : ")
password = input ("Enter Password : ")
    
if (username == "Omraj" and password == "Oma"):
        print ("Login Success")
else:
        if (username != "Omraj"):
            print ("Wrong Username")
        else:
            print ("Wrong Password")
            

            
            
        