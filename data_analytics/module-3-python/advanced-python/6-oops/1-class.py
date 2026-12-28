# what is class in oops ?
# A class is a group of member and its member function i.e called class 
# A class is a blue print of an  object 
# A class is nothing whenever we can not create its object 


# syntax 

# class className:
#     member function():
#         statements 
# create an object of class 
# call the member function 

         
# class A:
#     def __init__(self, name, age):
#         self.name=name 
#         self.age=age
# # create an object 
# obj=A("Noorie",22)
# print("The name of Users is :",obj.name)
# print("The age of Users is :",obj.age) 


class A:
    def display(name,age):
        Name="My name is :"+name 
        Age="My age is :",age 
        print(Name)
        print(Age)
# create an object
obj=A()
A.display("khushali",21)
        
        
         
