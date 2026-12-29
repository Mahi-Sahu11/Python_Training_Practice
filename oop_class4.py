#-----------------------------------------------------STATIC VARIABLE---------------------------------------#

class New:
    a=10 

    def __init__(self):
        self.name="Prachi"

obj1=New()
obj2=New()
obj3=New()
New.a=50
print(obj1.a)
print(obj2.a)
print(obj3.a)
print(New.a)