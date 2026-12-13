from collections import defaultdict

n=int(input())
a=list(map(int,input().split()))

d=defaultdict(int)
for i in range(n):
    d[a[i]]+=1

ans=0
for i in range(100,-1,-1):
    now=0
    for j in d:
        if j>=i:
            now+=d[j]
    # print(now,i)
    if now>=i:
        ans=max(ans,i)
print(ans)
