#-------------------------------------PARAMETERIZE CONSTRUCTOR-----------------#

class Hod:
    def __init__(self,name,mobile_no,email_id): 
        self.name=name
        self.email=email_id
        self.moblieno=mobile_no

    def show(self):
        print("name=",self.name)
        print("age:",self.email)
        print("rollno:",self.moblieno)

obj=Hod("Arjun","20202020","masterjha2gmail.com")
obj.show()