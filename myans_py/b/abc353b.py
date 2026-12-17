n,k=map(int,input().split())
a=list(map(int,input().split()))

ans=0
now=0
for i in range(n):
    if now+a[i]>k:
        ans+=1
        now=a[i]
    else:
        now+=a[i]
if now!=0:
    ans+=1

print(ans)
