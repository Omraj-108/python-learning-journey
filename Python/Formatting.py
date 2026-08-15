# format () Type :

a = 5
b = 10
sum =  a + b

# Normal Formatting

print ("language is {}". format ("python"))
print ("sum of {} & {} is {}". format (a,b, sum))

# Index Based Formatting

print ("sum of {1} & {0} is {2}".format(a,b,sum))

# Value Based Formatting

print ("values of vars {a} & {b}".format (a = 5, b = 10))


# f-stings formatting

a = 5
b = 10
print (f"sum of {a} & {b} is {a+b}")
print (f"avg of {a} & {b} is {(a+b)/2}")