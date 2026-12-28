# single inheritance is used to access parent class properties by its only one child class i.e called single inheritance
# A => B 
# Here a parent class is A 
# Here a derived class is B or child class 
# super().__init__(brand, model, year)
# python used super() method to access parent class property into ints child class 


# types of inheritance 
# 1- single inheritance 
# 2- multilevel inheritance 
# 3- multiple inheritance 



# examples of single inheritance 

class Car:
    def __init__(self,brand,model,year):
        self.brand=brand 
        self.model=model
        self.year=year 

class Mechanic(Car):
     def __init__(self, brand, model, year,mechanicname):
         super().__init__(brand, model, year)
         self.mechanicname=mechanicname

# create an obj 
obj=Mechanic("audy","audy sports A","1975","Mr. junaid")
print("Car name is :",obj.brand)
print("Car Model is :",obj.model)
print("Car Manufacturing years is :",obj.year)
print("Mechanic Name  is :",obj.mechanicname)

    
