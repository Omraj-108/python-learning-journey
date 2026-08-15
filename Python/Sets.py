s = {1,2,3,4,5}
print (type (s))
print (s)
print (len(s))

# Set never has duplicate elements

s1 = {1,2,2,4,5}  # It Skip 2 because it is double
print (s1)
print (len(s1))

# Set Methods

# Add Mehod
s2 = {1,2,3,4,5}
s2.add (6)
print (s2)

# Remove element in Set
s3 = {1,2,3,4,5}
s3.remove (1)
print (s2)

# Clear Function (Empty all the set)
s4 = {1,2,3,4,5}
s4.clear()
print(s4)

# Pop Function (Remove a Random Value) 
s5 = {1,2,3,4,5}
s5.pop ()
print (s5)

# Union Function (All the elements in both the sets)
s1 = {1,2,3,4,5}
s2 = {8,9,10,4,5}
print(s1.union (s2))

# Intersection Function (Common elements in both the sets)
s1 = {1,2,3,4,5}
s2 = {8,9,10,4,5}
print(s1.intersection (s2))
