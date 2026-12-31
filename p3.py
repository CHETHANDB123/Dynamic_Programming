#Prefix Sum Algorithm

a=[10,7,5,1,6,2,5]
dp=[0]*len(a)
dp[0]=a[0]
for i in range(1,len(a)-1+1,1):
    dp[i]=dp[i-1]+a[i]
print(dp)
print(a)