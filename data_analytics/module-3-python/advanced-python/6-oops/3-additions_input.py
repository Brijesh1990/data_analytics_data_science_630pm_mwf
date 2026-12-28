class Add:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        self.c=a+b
# create an object 
a=int(input("Enter a values :"))
b=int(input("Enter b values :"))
obj=Add(a,b)
print("Additions of Numbers is :",obj.c)

    