l=list(map(int,input("Enter Values").split()))
odd=0
even=0
for i in l:
    if i%2==0:
        even+=1
    else:
        odd+=1
print("odd:",odd,"even:",even)


