n=int(input())
d=list(map(int, input().split()))

ans=[]
for i in range(n-1):
    ansi=[]
    s=0
    for j in range(i,n-1):
        s+=d[j]
        ansi.append(s)
    ans.append(ansi)

for i in ans:
    print(*i)
