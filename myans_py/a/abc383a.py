from collections import defaultdict
n=int(input())
d=defaultdict(int)
mv=0
for i in range(n):
    t,v=map(int,input().split())
    d[t]=v
    mv=max(mv,t)
ans=0
for i in range(1,mv+1):
    ans=max(0,ans-1)
    ans+=d[i]
    if i==mv:
        continue

    # print(ans,i)
print(ans)
