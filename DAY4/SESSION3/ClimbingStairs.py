class Solution:
    def climbStairs(self, n: int) -> int:
        def climbingStairs(n):
            if n==1 and n==0:
                return 1
            return climbingStairs(n-1)+climbingStairs(n-2)
        print(climbingStairs(n))
