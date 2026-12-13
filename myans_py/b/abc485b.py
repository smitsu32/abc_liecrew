n,m=map(int,input().split())
s=[input() for i in range(n)]

fl,fc=[False]*n,[False]*m
for i in range(n):
    for j in range(m):
        if s[i][j]=='o':
            fl[i]=True
            fc[j]=True

for i in range(n):
    if not fl[i]:
        print('Faucet',i+1)
for i in range(m):
    if not fc[i]:
        print('Drain',i+1)
