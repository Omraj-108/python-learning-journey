count = 1  # Iterator

while (count <= 5):
    print ("Hello World")
    count += 1
    
    # Print 1 to 5
    
i = 1
while (i<=5):
    print (i)
    i+=1
    
    # Reverse 5 to 1
    
i = 5
while (i >= 1):
 print(i)
 i -= 1
 
# Multiplication table

n = int (input("Enter Number : "))
i = 1
while (i<=10):
    print (n*i)
    i+= 1
    
    # Range Function
    
    for i in range (5):  # Only stop Parameter
        print (i)
        
    for i in range (1,10) :   # Start & Stop Parameter
         print (i) 
         
    for i in range (0,10,2) :  # Start, Stop & Step Parameter
        print (i)     
    
    # Sum Of N Numbers
    
    n = int (input ("Enter Number :" ))
sum = 0
for i in range (1, n+1) :
 sum += i
 print ("Sum = ", sum)
 
 # Functions
 
 def sum (a , b) : 
  s = a+b
  return s

ans = sum (3,4)
print (ans)

# function take 3 numbers and calculate the average


def average (a,b,c):
    avg = a+b+c
    return avg /3

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

ans = average (a,b,c)
print (ans)

# Lambda Function

sum = lambda a,b : a+b   # Sum Of A Number.
print (sum (2,4))

average = lambda a,b : (a+b)/2  # Average of a number.
print (average(2,18))

# Factorial of n

def factorial (n) :
    fact = 1
    for i in range (1, n+1) :
     fact = fact * i
    return fact

n = int (input ("Enter Number : "))
print (factorial (n))
    

   