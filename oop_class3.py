#-----------------------------------------INSTANCE VARIABLE----------------------------#
#Instance variable is object dependent and it create separete memrory for each object..

class New:
    def __init__(self):
        self.a=10

obj1=New()
obj2=New()
obj3=New()
obj1.a=20
obj2.a=30
print(obj1.a)
print(obj2.a)
print(obj3.a)
print(id(obj1.a))
print(id(obj2.a))
print(id(obj3.a))