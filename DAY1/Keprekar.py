m = int(input())
n = str(m**2)
p= "" 
q=""

for i in range(0,len(n)-1):
    p = n[0:i+1]
    q =n[i+1::]
    p =int(p)
    q = int(q)
    if p+q == m:
        print("True", p,q)


