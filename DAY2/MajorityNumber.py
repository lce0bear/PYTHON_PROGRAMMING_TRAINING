#Brute Force
nums=[3,2,3]
mcount=0
value=0
for i in nums:
    count = 0
    for j in nums:
        if j==i:
            count+=1
    if count>mcount:
        mcount=count
print(value)


# Boyer-Moore Voting Algorithm
nums=[3,2,3]
count=0
candidate=0
for num in nums:
    if count==0:
        candidate=num
    if num==candidate:
        count+=1
    else:
        count-=1
print(candidate)