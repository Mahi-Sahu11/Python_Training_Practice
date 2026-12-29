arr=[[1,2,3,4],
     [4,5,6,7],
     [8,9,10,11],
     [12,13,14,15]] 
for i in range(0,4):
    print(arr[i].pop()) #Outer loop or first loop is for row only, so it will access each row one by one and will pop its last element and give it as a result.