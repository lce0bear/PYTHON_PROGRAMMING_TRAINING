def thirdMax(nums):
    x=set(nums)
    x=sorted(x,reverse=True)
    if len(x)<3:
        return x[0]
    else: 
        return x[2]
