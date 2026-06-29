n=4
dp=[0]*(n+1)
# Initial Values
dp[0]=1
dp[1]=1
# Fill DP Array
for i in range(2,n+1):
    dp[i]=dp[i-1]+dp[i-2]
print(dp[n])
