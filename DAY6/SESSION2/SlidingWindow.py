# l=list(map(int,input("Enter numbers:").split()))
# k=int(input("Enter k:"))
# l=sorted(l)
# left=0
# right=1
# window=[]
# maxLen=0
# for i in range(len(l)):
#     window=l[left:right]
#     if (window[len(window)-1]-window[0]) <=k:
#         right+=1
#         maxLen=max(maxLen,len(window))
#     else:
#         left+=1
# print(maxLen)

def longestWindow(nums,k):
    left = 0 
    maxLen= 0 
    for right in range(len(nums)):
        while nums[right]-nums[left]>k:
            left+=1
            maxLen=max(maxLen,right-left+1)
    return maxLen

# Driver Code
nums=[1,3,5,7,9]
k=4
print(longestWindow(nums,k))
