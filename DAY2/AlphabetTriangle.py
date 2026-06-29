n=5
m="ABCDEFGHIJKLMNOPQRSTUVWXYZ"
for i in range(1,n+1):
    for i in range(0,i):
        print(m[i],end=" ")
    print()
