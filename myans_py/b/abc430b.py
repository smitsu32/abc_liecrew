n,m=map(int, input().split())
s=[input() for i in range(n)]

cnt=set()
for i in range(n-m+1):
    for j in range(n-m+1):
        t=[]
        for k in range(m):
            t.append(s[i+k][j:j+m])
        cnt.add(tuple(t))

print(len(cnt))
