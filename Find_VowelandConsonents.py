#name="prashant" 
#vowel=""
#consonenets=""

#for i in name:
#   if i in 'aeiou':
#       vowel+=1
#   else:
#       consonent+=1


value="helloworld"
vowel=0
consonent=0
data=['a','e','i','o','u']
for i in value:
    if i in data:
        vowel +=1
    else:
        consonent +=1

print("Vowel:", vowel)
print("Consonenet:",consonent)

