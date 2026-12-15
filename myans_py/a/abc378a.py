from collections import defaultdict
a=list(map(int, input().split()))
n=4

d=defaultdict(int)
for i in range(n):
    d[a[i]]+=1

ans=0
for k,v in d.items():
    ans+=v//2
print(ans)
