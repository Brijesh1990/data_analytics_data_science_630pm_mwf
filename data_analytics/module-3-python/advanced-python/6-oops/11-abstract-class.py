# This is a features of oops
# absract class is a class which is declared with abstract keyword. 
# It can have abstract methods and concrete methods. 
# An abstract method is a method that is declared, but contains no implementation.
# Abstract classes cannot be instantiated, but they can be subclassed. When an abstract class is subclassed, the subclass usually provides implementations for all of the abstract methods in its parent class. 
# Abstract classes are useful when you want to provide a common interface for a group of related classes.

# abstract class is used for abstraction. Abstraction is a process of hiding the implementation details and showing only functionality to the user. In python, we can achieve abstraction by using abstract classes and methods.

# example of abstract class and abstract method in python

from abc import ABC, abstractmethod
class Greet(ABC):
    @abstractmethod
    def greet(self,name,age):
        self.name=name
        self.age=age
        
class GreetImpl(Greet):
    def greet(self,name,age):
        print(f"Hello {name}, you are {age} years old.")
# create an obj
object=GreetImpl()
object.greet("Alice", 30)
        