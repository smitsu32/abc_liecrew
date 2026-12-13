n,m=map(int,input().split())
a=list(map(int,input().split()))
b=list(map(int,input().split()))

d=set()
for i in range(m):
    for j in range(n):
        if j not in d and b[i]==a[j]:
            d.add(j)
            break

ans=[]
for i in range(n):
    if i not in d:
        ans.append(a[i])
print(*ans)
