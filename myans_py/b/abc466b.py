n,m=map(int, input().split())
ans=[-1]*m

for i in range(n):
    c,s=map(int, input().split())
    c-=1
    ans[c]=max(ans[c],s)

print(*ans)
