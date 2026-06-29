# class Solution:
#     def shipWithinDays(self, weights: List[int], days: int) -> int:
#         def shippingCapacity(weights,days):
#             left=1
#             right=sum(weights)

#             while left<=right:
#                 mid = left+(right-left)//2
#                 total_days=1
#                 current_load=0
#                 for weight in weights:
#                     if current_load+weight>mid:
#                         total_days+=1
#                         current_load=0
#                     current_load+=weight

#                 if total_days<=days:
#                     answer=mid
#                     right=mid-1

#                 else:
#                     left=mid+1

#             return answer
#         return shippingCapacity(weights,days) 
