#-------------------------------STATIC METHOD-----------------------------------#

class Student:
    #by using class name we can access static method

    @staticmethod #decorator 
    def get_personal_detail(firstname,lastname):
        print("Your personal detail=",firstname,lastname)

    @staticmethod 
    def contact_detail(mobile_no,rollno):
        print("Your contact detail=",mobile_no,rollno)

Student.get_personal_detail("Mahi","Sahu")
Student.contact_detail(9767435992,1001)