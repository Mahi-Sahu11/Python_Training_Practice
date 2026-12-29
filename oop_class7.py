class Student:
    def __init__(self): #constructor
        self.s_name="Mahi"
        self.s_rollno=101 # declaring a instance var inside a 

    def getdata(self):
        self.s_mb=9767435992 #declaring a instance var inside a 

obj=Student()
obj.getdata()
del obj.s_mb 
obj.s_branch="CS"
print(obj.__dict__)