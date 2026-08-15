# Instance method

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    # Instance method
    def get_info(self):
        print(f"Name: {self.name}, Marks: {self.marks}")

s1 = Student("Omraj", 90)
s1.get_info()


 # Class Method
 
class Laptop :
    stotage_type = "ssd"
    
    def __init__(self, RAM, storage) :
        self.RAM = RAM
        self.storage = storage
    
    # Class Method
    
    @classmethod    
    def get_info (cls):
        print (f"storage type = {cls.stotage_type}")
        
l1 = Laptop ("16gb" , "512gb")
l1.get_info ()      

# Static Method

class Laptop :
    stotage_type = "ssd"
    
    def __init__(self, RAM, storage) :
        self.RAM = RAM
        self.storage = storage
        
    @staticmethod
    def calc_discount (price, discount):
       final_price = price - (discount * price / 100)
       print (f"discounted price = {final_price}")   
       
l1 = Laptop ("16gb" , "512gb")
Laptop.calc_discount(100, 10)      

