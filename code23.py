#-----------------------TYPE CASTING-------------------------#

#for int
print(int(3.14))
print(int(True))
print(int(False))
print(int("4"))
#print(int("4.22")) ----->This will give Error, can not convert floating value string into int
#print(int(10+5j)) -------> This will give Error, can not convert complex value into int


#for float 
print(float(3))
print(float(True))
print(float(False))
print(float(4.22)) 
print(float("4")) 
#print(float(10+5j)) -------> This will give Error, can not convert complex value into float
#print(float("name")) ----->This will give Error


#for Complex 
print(complex(3))
print(complex(12.5))
print(complex(True))
print(complex(False))
print(complex("5"))
print(complex("5.6"))
print(complex(5,-3))
print(complex(True, False))
#print(complex("name")) ----->This will give Error


#for Bool
print(bool())
print(bool(0))
print(bool(0.0))
print(bool(0+0j))
print(bool(15))
print(bool(3.14))
print(bool(1+2j))
print(bool(-1))
print(bool(True))
print(bool(False))
print(bool("Mahi")) 



