from collections import defaultdict

n=int(input())
a=list(map(int, input().split()))
d=defaultdict(int)
ans=sum(a)
for i in range(n):
    d[a[i]]+=1
    if d[a[i]]%2==0:
        ans-=a[i]*2
print(ans)
