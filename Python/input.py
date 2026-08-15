username = input ("Enter Your goodname:")
print ("Welcome", username)

#sum of two numbers
a= input ("Enter value of a:")
b= input ("Enter value of b:")
sum = a+b
print(sum)  

# We get output as 105 because here whenever we take input it takes in the form of string and this is called concatenation.
# to avoid this  we do type casting here, and convert in into the integer data. so the code will be like

a  = int (input ("Enter value of a:"))
b  = int (input ("Enter value of b:"))
sum = a+b
print(sum)