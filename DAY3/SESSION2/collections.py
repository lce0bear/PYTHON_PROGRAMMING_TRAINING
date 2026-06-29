list=eval(input("Enter a list of tuples:"))
k=int(input("Enter index:"))
p=1
for i in range(len(list)):
    p*=(list[i][k])
print(f"Product of {k}th index: {p}")

