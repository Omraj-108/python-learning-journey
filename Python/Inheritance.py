class Employee:
    start_time = "10 AM"
    end_time = "5 AM"
    
class Teacher (Employee) :
    def __init__(self, name, subject):
        self.name = name
        self.subject = subject
        
t1 = Teacher("Rahul Kumar" , "Python")
print (t1.name, t1.subject, t1.start_time, t1.end_time) 
       