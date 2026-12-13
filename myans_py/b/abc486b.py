n,m=map(int,input().split())
a=list(map(int,input().split()))
for i in range(m):
    x,y=map(int,input().split())
    for j in range(n):
        if a[j]==x:
            a[j]=y
            break
a.sort()
print(*a)
