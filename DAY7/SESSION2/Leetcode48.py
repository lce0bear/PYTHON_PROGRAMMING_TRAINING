l=[[1,2,3],[4,5,6],[7,8,9]]

for i in range(len(l)):
    for j in range(i+1,len(l)):
        temp=l[i][j]
        l[i][j]=l[j][i]
        l[j][i]=temp

for row in l:
    row.reverse()
print(l)