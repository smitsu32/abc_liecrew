n,k=map(int,input().split())
a=list(map(int,input().split()))
ans=0
for i in range(n-1):
    if (a[i]<=k<=a[i+1] or a[i+1]<=k<=a[i]) and a[i+1]!=k:
        ans+=1
if a[-1]==k: ans+=1
print(ans)
