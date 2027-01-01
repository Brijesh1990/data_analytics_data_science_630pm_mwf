# encapsulation is a features of oops
# encapsulation wraps the data and methods into a single unit called class. It restricts direct access to some of the object's components, which can prevent the accidental modification of data. This is done by making the attributes private and providing public getter and setter methods to access and update the values of private attributes.

# encapsulation is used for data hidding and data visibality. It is used to restrict access to methods and variables from outside the class. It is used to protect the data from unauthorized access and modification.

# data visibility process done in encapsulation using access modifiers. There are three types of access modifiers in python.
# 1- public access modifier
# 2- protected access modifier
# 3- private access modifier

# public access modifier: Public members are accessible from anywhere in the program. They can be accessed from outside the class as well as inside the class. In python, all members are public by default.

# protected access modifier: Protected members are accessible from within the class and its subclasses. In python, a single underscore prefix (e.g., _variable) is used to indicate a protected member.

# private access modifier: Private members are accessible only from within the class. In python, a double underscore prefix (e.g., __variable) is used to indicate a private member.


# examples of public access modifier :

# class Student:
#     def __init__(self, name, age):
#         self.name = name  # public attribute
#         self.age = age    # public attribute

#     def display(self):  # public method
#         print("Name:", self.name)
#         print("Age:", self.age)
# # create an obj
# obj=Student("junaid", 25)
# print("Student Name is :",obj.name) # public accessible from outside the class
# print("Student Age is :",obj.age) # public accessible from outside the class
# obj.display()


# exampless of protected access modifier :

# class Student:
#     def __init__(self, name, age):
#         self._name = name  # protected attribute
#         self._age = age    # protected attribute

#     def display(self):  # public method
#         print("Name:", self._name) # protected accessible from outside the class
#         print("Age:", self._age)   # protected accessible from outside the class
        
# class College(Student):
#     def __init__(self, name, age, college_name):
#         super().__init__(name, age)
#         self.college_name = college_name  # public attribute

#     def display_college(self):  # public method
#         print("College Name:", self.college_name) # public accessible from outside the class
#         print("Student Name:", self._name) # protected accessible from outside the class
#         print("Student Age:", self._age)   # protected accessible from outside the class
# # create an obj
# obj=College("junaid", 25, "FAST")
# print("College Name is :",obj.college_name) # public accessible from outside the class
# obj.display_college() # protected accessible from outside the class


# examples of private access modifier :

# class Student:

#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age

#     # Public method
#     def display(self):
#         print("Name:", self.__name)
#         print("Age:", self.__age)

#     # Getter methods
#     def get_name(self):
#         return self.__name

#     def get_age(self):
#         return self.__age

#     # Setter methods
#     def set_name(self, name):
#         self.__name = name

#     def set_age(self, age):
#         self.__age = age


# # Create an object
# obj = Student("junaid", 25)

# # Update private attributes using setter methods
# obj.set_name("ahmed")
# obj.set_age(30)

# # Access private attributes using getter methods
# print("Student Name:", obj.get_name())
# print("Student Age:", obj.get_age())

# # Display student details
# obj.display()

# not accessible from outside the class

# class A:
#     def __init__(self, name, age):
#         self.__name = name  # private attribute
#         self.__age = age    # private attribute

# def get_name(self):
#         return self.__name

# def get_age(self):
#         return self.__age
# # create an obj
# obj=A("junaid", 25)
# print("Name:", obj.get_name())
# print("Age:", obj.get_age())

# accessible from outside the class using getter methods
# accessible from outside the class using setter methods

class A:
    def __init__(self, name, age):
        self.__name = name  # private attribute
        self.__age = age    # private attribute
        
    def get_name(self):
        return self.__name

    def get_age(self):
        return self.__age
# create an obj
obj=A("junaid", 25)
print("Name:", obj.get_name())
print("Age:", obj.get_age())