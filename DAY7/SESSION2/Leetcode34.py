def binarySearch(l, target):
    left = 0
    right = len(l) - 1
    ans=0
    while left <= right:
        mid = left+(right-left)//2

        if l[mid] == target:
            ans=mid
            right=mid-1

        elif l[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return ans

def findLast(l,taget):
    left=0
    right=len(l)-1
    ans=-1
    while left<=right:
        mid=left+(right-left)//2
        if l[mid]==target:
            ans=mid
            left=mid+1
        elif l[mid] < target:
            left=mid+1
        else:
            right = mid-1
    return ans

l=[5,7,7,8,8,10]
target=8
print(binarySearch(l,target))
print(findLast(l,target))