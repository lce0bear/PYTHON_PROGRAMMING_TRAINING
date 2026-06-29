u = int(input())
if u <=100 and u>0:
    bill = u*1.5
elif u <= 200 and u>0:
    u=u-100
    bill= 100*1.5 + u*2.5
else:
    u=u-200
    bill = bill= 100*1.5 + 100*2.5 + u*4
print(bill)
