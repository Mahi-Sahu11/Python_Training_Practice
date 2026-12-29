#-------------------------------------CONSTRUCTOR-----------------------------------#

class NewClass:
    def __init__(self):
        print("constructor always execute first")
    def show(self):
        print("welcome to class level programming")

obj=NewClass() #Creating a object
print(obj)
obj.show()
obj1=NewClass()