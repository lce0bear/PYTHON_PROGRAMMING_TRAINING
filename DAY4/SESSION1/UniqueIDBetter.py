l=[101,102,101,103]
l1=[]
for i in range(len(l)):
    if l.count(l[i]) ==1:
        l1.append(l[i])
print(l1)