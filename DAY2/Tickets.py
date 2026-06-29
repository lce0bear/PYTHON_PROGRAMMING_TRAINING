t=int(input("Enter number of tickets:"))
p=float(input("Enter price of ticket:"))
c=int(input("Enter category number:"))
total=t*p
d=0
if c==1:
    d+=5/100
if t>15:
    d+=20/100
discnt_total=total-(total*d)
if c==1:
    if t>15:
        print("Max tickets discount and student discount")
    else:
        print("Student Discount")
elif c==0:
    if t>15:
        print("Max Ticket Discount")
else:
    print("No Discount")
print(discnt_total)
