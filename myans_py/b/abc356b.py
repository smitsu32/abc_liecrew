n,m=map(int, input().split())
a=list(map(int, input().split()))
x=[list(map(int, input().split())) for i in range(n)]

cnt=[0]*m
for i in range(m):
    for j in range(n):
        cnt[i]+=x[j][i]

f=True
for i in range(m):
    if cnt[i]<a[i]:
        f=False
        break
print('Yes' if f else 'No')
