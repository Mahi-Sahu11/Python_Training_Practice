v=['a','e','i','o','u']
w=input("Enter the word:")
found=[]
for i in w:
    if i in v:
        if i not in found:
            found.append(i)
print("Found Vowel=",found)
print("Unique Vowels=",len(found),"from the given word=",w)