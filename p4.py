#KADANE ALGORITHM

a=[2,-5,0,10,-9,1,2,6,0,5,-9,10,1,-5,6]
dp=[0]*len(a)
dp[0]=a[0]

for i in range(1,len(a)-1+1,1):
    dp[i]=max(dp[i-1]+a[i],a[i])
print("Max =",max(dp))