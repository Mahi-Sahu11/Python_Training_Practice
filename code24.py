#1. rstrip()====> To remove spaces at right hand side
#2. lstrip()====> To remove spaces at left hand side
#3. strip()====> To remove spaces from both side 

programming=input("Enter your programming Name:")
p_name=programming.strip()
if p_name=='Python':
    print(p_name)
elif p_name=='Java':
    print(p_name)
elif p_name=="Cpp":
    print(p_name)
else:
    print("Wrong programming name")