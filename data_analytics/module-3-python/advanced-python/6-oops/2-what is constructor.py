# A constructor is a same name of class 
# when we create an object of class constructor automatically called
# in python we create constructor look like  __init__()

class Animal:
    def __init__(self,petname, age, breed):
        self.petname=petname
        self.age=age
        self.breed=breed 
        
obj=Animal("Tiger",24,"Bull Dog")
print("ANimal name is :",obj.petname)
print("ANimal age is :",obj.age)
print("ANimal breed is :",obj.breed)
 
