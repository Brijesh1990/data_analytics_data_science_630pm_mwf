# multilevel inheritance is used to access parent class properties by its  child class and access child class properties by its own child class i.e called multilevel inheritance

# A => B  => C => D
# Here a parent class is A 
# Here a derived class is B or child class 
# super().__init__(brand, model, year)
# python used super() method to access parent class property into its child class 


# types of inheritance 
# 1- single inheritance 
# 2- multilevel inheritance 
# 3- multiple inheritance 

# examples of multilevel inheritance 

class Car:
    def __init__(self,brand,model,year):
        self.brand=brand 
        self.model=model
        self.year=year 

class Mechanic(Car):
     def __init__(self, brand, model, year,mechanicname):
         super().__init__(brand, model, year)
         self.mechanicname=mechanicname

class CarOwner(Mechanic):
    def __init__(self, brand, model, year, mechanicname, ownername):
        super().__init__(brand, model, year, mechanicname)
        self.ownername = ownername
        
# create an obj 
obj=CarOwner("audy","audy sports A","1975","Mr. junaid","Mr. Ahmed")
print("Car name is :",obj.brand)
print("Car Model is :",obj.model)
print("Car Manufacturing years is :",obj.year)
print("Mechanic Name  is :",obj.mechanicname)
print("Owner Name  is :",obj.ownername)
