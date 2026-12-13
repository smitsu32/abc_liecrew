n,k=map(int,input().split())

ans=0
for i in range(1,n+1):
    sm=0
    while i>0:
        sm+=i%10
        i//=10
    if sm==k:
        ans+=1

print(ans)
