l=eval(input("Enter Product IDs:"))
l1=tuple(l)
s=set(l)
for i in s:
    if i in l:
        l.remove(i)
l1=list(l1)
l2=[]
for i in l1:
    if i in l:
        continue
    l2.append(i)
print(l2)
