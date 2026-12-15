n,c=map(int,input().split())
t=list(map(int,input().split()))

ans=1
lst=t[0]
for i in range(1,n):
    if t[i]-lst>=c:
        ans+=1
        lst=t[i]

print(ans)
