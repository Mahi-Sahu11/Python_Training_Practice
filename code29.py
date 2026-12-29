#WAP to accept three paper marks and calculate total marks, percentage and display and check if percentage is greater than equal to 65 and gender is male so he is eligible else not eligible

p1=int(input("Enter marks of p1:"))
p2=int(input("Enter marks of p2:"))
p3=int(input("Enter marks of p3:"))

Total_Marks=(p1+p2+p3)
print("Total_Marks:", Total_Marks)

percentage= Total_Marks/3.0
print("Percentage:", percentage)

gender=input("Enter gender M/F:")

if percentage>=65 and gender=='M':
    print("Candidate is Eligilbe")
else:
    print("Candidate is not Eligilbe")
