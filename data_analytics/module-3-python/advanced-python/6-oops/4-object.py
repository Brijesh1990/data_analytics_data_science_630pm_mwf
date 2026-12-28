# object is an instances of class 
# object is an examples of class 
# we create an object of class 
# class and object is co-related with each other 
# we create a class as constructor and create an object of class constructor automatically called 

class A:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        self.c=a*b
#create an object 
obj=A(10,20) # here A() is an object of class A 
print("Multiplication of Numbers is :",obj.c) 
