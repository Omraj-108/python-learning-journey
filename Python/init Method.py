# init Method (Default Constructor: Has only one parameter pass i.e "Self" in this case)

class Subject :
    def __init__(self):
        print ("Constructor was called....")
        
sub1 = Subject () 
sub2 = Subject () 
sub3 = Subject () 

# If we want to define name for every student separately
# (Parameterized Constructor: Has different more parametes other than Self i.e "name" in those case )

class Student:
    def __init__(self, name) :
        self.name = name
     
stu1 = Student("Omraj") 
stu2 = Student("Samru")          
stu3 = Student("Ram")   

print (stu1.name)
print (stu2.name)
print (stu3.name)

# If we want to define name and CGPA for every student separately
# (Parameterized Constructor : self, name, CGPA)

class Student :
    def __init__(self, name, CGPA):
        self.name = name
        self.CGPA = CGPA
        
    def get_CGPA (self):    # Another function to get the CGPA of Student
        return self.CGPA      
 
stu1 = Student ("Omraj" , 8.2)
stu2 = Student ("Ram" , 7.2)

print (stu1.name)
print (stu2.CGPA)     
print (stu1.get_CGPA ())