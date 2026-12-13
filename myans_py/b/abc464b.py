h,w=map(int, input().split())
c=[input() for i in range(h)]

INF=10**18
hmn,hmx,wmn,wmx=INF,-1,INF,-1
for i in range(h):
    for j in range(w):
        if c[i][j]=='#':
            hmn=min(hmn,i)
            hmx=max(hmx,i)
            wmn=min(wmn,j)
            wmx=max(wmx,j)

for i in range(hmn,hmx+1):
    ansi=c[i][wmn:wmx+1]
    print(*ansi,sep='')
