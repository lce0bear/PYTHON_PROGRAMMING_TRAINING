'''square = lambda a:a*a
l= eval(input("Enter List:"))
for i in range(len(l)):
    l[i]=square(l[i])
print(l) '''
l= list(map(lambda x:int(x)*int(x),input("Enter Digits:")))
print(l)
