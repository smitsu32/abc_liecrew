from collections import defaultdict

n=int(input())
c=list(map(int, input().split()))

d=defaultdict(int)
for i in c:
    d[i]+=1

print(n-max(d.values()))
