# method overloading is a feature of oops which allows us to use same method name with different functionality or different number of arguments in same class.

# examples of method overloading

class Car:
    def __init__(self,brand,model,year):
        self.brand=brand 
        self.model=model
        self.year=year 
    
    def carinfo(self):
        print("Car name is :",self.brand)
        print("Car Model is :",self.model)
        print("Car Manufacturing years is :",self.year)
    # method overloading is a feature of oops which allows us to use same method name with different functionality or different number of arguments in same class.
    def carinfo(self,mechanicname):
        print("Car name is :",self.brand)
        print("Car Model is :",self.model)
        print("Car Manufacturing years is :",self.year)
        print("Mechanic Name  is :",mechanicname)
        
# create an obj
obj=Car("audy","audy sports A","1975")
obj.carinfo("Mr. junaid")