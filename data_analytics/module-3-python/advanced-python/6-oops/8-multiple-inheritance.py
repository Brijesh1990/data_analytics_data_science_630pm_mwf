# multiple inheritance is used to access properties of multiple parent classes by its child class i.e called multiple inheritance

# note : python and c++ support multiple inheritance but java and c# does not support multiple inheritance


# A => B  => C => D
# Here a parent class is A
# Here a derived class is B or child class
# super().__init__(brand, model, year)
# python used super() method to access parent class property into its child class
# when we used multiple inheritance then we used super() method to access parent class property into its child class but we have to use super() method in the order of parent classes which are used in child class

# A => B  => C => D
# A.__init__(self,brand, model, year)


class A:
    def __init__(self,brand,model,year):
        self.brand=brand 
        self.model=model
        self.year=year
class B:
    def __init__(self,mechanicname):
        self.mechanicname=mechanicname

class C:
    def __init__(self,ownername):
        self.ownername=ownername

class D(A,B,C):
    def __init__(self, brand, model, year, mechanicname, ownername):
        A.__init__(self,brand, model, year)
        B.__init__(self,mechanicname)
        C.__init__(self,ownername)
        
# create an obj
obj=D("audy","audy sports A","1975","Mr. junaid","Mr. Ahmed")
print("Car name is :",obj.brand)
print("Car Model is :",obj.model)
print("Car Manufacturing years is :",obj.year)
print("Mechanic Name  is :",obj.mechanicname)
print("Owner Name  is :",obj.ownername)