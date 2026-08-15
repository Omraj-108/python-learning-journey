# Attributes(Class Attribute & Instance Attribute)

class Student :
    
    college_name = "ABC College"   # Class Attribute
    def __init__(self, name, cgpa):
        self.name = name   # Instance Attribute
        self.cgpa = cgpa   # Instance Attribute
        
stu1 = Student ("Omraj", 8.7)
stu2 = Student ("Ram", 9.0)
    
print (stu1.name)               # Instance attribute call by object name
print(stu2.cgpa)                # Instance attribute call by object name
print (Student.college_name)    # Class Attribute call by class name
    
       