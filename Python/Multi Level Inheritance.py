class Employee:
    start_time = "10AM"
    end_time = "5PM"
    
class AdminStaff (Employee):
    def __init__(self , role):
        self.role = role
        
class Accountant (AdminStaff):
    def __init__(self, salary, role):
        super().__init__(role)          # Keyword to call constructor in parent class.
        self.salary = salary
        
acc = Accountant (25000, "CA")
print (acc.salary, acc.role, acc.start_time, acc.end_time)                    
        