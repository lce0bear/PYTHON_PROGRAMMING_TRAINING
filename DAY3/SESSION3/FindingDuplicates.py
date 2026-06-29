l=list(map(int,input("Enter a list:").split()))
s=set(l)
if len(l)==len(s):
    print(False)
else:
    print(True)
