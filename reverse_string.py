#name="prashantjha"
#rev=""
#print(name[::-1])

#for i in name:
 #   rev=i+rev 
#print(rev)


#-------------------Method 2-----------------#
name="prashant"
n=len(name) 
for i in range(n-1,-1,-1):
    print(name[i],end="")