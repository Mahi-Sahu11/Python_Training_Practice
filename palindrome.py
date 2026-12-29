#----------------Using Loop----------------#
name="madam"
new=""

for i in name:
    new=i+new
print(new) 

if new==name:
    print("Palindrome")
else:
    print("Not Palindrome")



#----------------By Not Using Loop--------------#

name="racecar"
print(name)
if name==name[::-1]:
    print("Palindrome")
else:
    print("Not Parlindrome") 