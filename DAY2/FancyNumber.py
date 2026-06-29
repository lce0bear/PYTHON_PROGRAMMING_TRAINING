n=input("Enter Number:")
cnt=0
j=0
inc=False
dec=False
for i in range(0,len(n)-1):
    if int(n[i+1]) == int(n[i])+1:
        inc=True
    if int(n[i+1]) == int(n[i])-1:
        dec=True
if inc:
    print("Fancy")
elif dec:
    print("Fancy")
else:
    print("Not Fancy")
    