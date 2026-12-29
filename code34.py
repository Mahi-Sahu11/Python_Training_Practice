message=input("Enter message:")
count=0 

for i in message:
    if i in '!@#$%^&*':
        count=count+1

print(count)