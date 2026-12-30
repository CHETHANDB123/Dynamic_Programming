# PICK 3 array of numbers , indexes i<j & j<k and a[i]<a[j] & a[j]<a[k] and sum of that 3 sholud be maximum

a=[10,7,3,5,10,10,7,5,11,1,3]
dp=[]
for i in range(1,len(a)-2+1,1):
    x=min(a[:i-1+1])
    y=a[i]
    z=max(a[i+1:])                             ### (3,10,11) here 10 is the reference element like i and 3 is i-1 and 11 is i+1
    if(x<y & y<z):
        dp.append(x+y+z)
print(max(dp))