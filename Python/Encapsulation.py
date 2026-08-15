class BankAccount :
    def __init__(self, name, balance):
        self.name = name # public attribute
        self._balance = balance # protected attribute
        
acc1 = BankAccount ("Omraj Kamble", 100000)   
print (acc1.name, acc1._balance)  

# Here in output we can access the account balance value because it is protected attribute   


class BankAccount :
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance  # Private Attribute
        
    def get_balance (self):       # We use get function we access the pivate attribute value
        return self.__balance
    
    def set_balance (self, NewBal):   # Setter Function
        self.__balance = NewBal       # Private data is set newly
        
acc2 = BankAccount ("Oma" , 100)     
acc2.set_balance (20000) 
print (acc2.name , acc2.get_balance ())  