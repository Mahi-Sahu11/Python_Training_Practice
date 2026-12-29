#WAP to return multiple value at a time..

def arithmetic(val1,val2): #called function
    add=val_1+val_2
    sub=val_1-val_2
    mul=val_1*val_2 
    div=val_1/val_2

    return add,sub,mul,div

val_1=int(input("Enter value 1:"))
val_2=int(input("Enter value 2:"))
#print(arithmetic(val_1,val_2)) #calling function
result=arithmetic(val_1,val_2)
print("Arithmetic Result:",result)


