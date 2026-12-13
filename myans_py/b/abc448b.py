n,m=map(int, input().split())
c=list(map(int, input().split()))
l=[0]*m
for i in range(n):
    a,b=map(int, input().split())
    l[a-1]=min(c[a-1],l[a-1]+b)
print(sum(l))
