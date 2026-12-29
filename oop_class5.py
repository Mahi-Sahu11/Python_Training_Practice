class College:
    collegename="Modern College" #static variable(1 memeory)

    def __init__(self):
        self.studentname="prashant"  #instance variable(3 separate memory)

principal=College()
teacher=College()
accountant=College()

print("Principal=",principal.collegename,"....",principal.studentname)
print("Teacher=",teacher.collegename,"....",teacher.studentname)
print("Accountant=",accountant.collegename,"....",accountant.studentname)

College.collegename="HBD" #Second way to add static variable
principal.studentname="Aashish"

print("Principal=",principal.collegename,"|",principal.studentname)
print("Teacher=",teacher.collegename,"|",teacher.studentname)
print("Accountant=",accountant.collegename,"|",accountant.studentname)