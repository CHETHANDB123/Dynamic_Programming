# BEST TIME TO BUY & SELL THE STOCKS
a=[5,7,1,3,8,2,6,1,5]
dp=[]
for i in range(0,len(a)-2+1,1):
    print("Buy=",min(a[:i+1]),"Sell=",max(a[i+1:]))
    dp.append(max(a[i+1:])-min(a[:i+1]))
print("\nProfit=",max(dp))