# method overriding is a feature of oops which allows us to use same method name with same functionality or same number of arguments in different classes

# examples of method overriding

class Car:
    def __init__(self,brand,model,year):
        self.brand=brand 
        self.model=model
        self.year=year 
    
    def carinfo(self):
        print("Car name is :",self.brand)
        print("Car Model is :",self.model)
        print("Car Manufacturing years is :",self.year)

class ElectricCar(Car):
    def __init__(self, brand, model, year, battery_capacity, charging_time, range):
        super().__init__(brand, model, year)
        self.battery_capacity = battery_capacity
        self.charging_time = charging_time
        self.range = range
     
    def carinfo(self):
        super().carinfo()
        print("Battery Capacity is :",self.battery_capacity)
        print("Charging Time is :",self.charging_time)
        print("Range is :",self.range)
        
# create an obj
obj=ElectricCar("audy","audy sports A","1975","100 kWh","1 hour","300 miles")
obj.carinfo()