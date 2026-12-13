n,m,k=map(int, input().split())
l=[0]*n
ans=[]
for i in range(k):
    a,b=map(int, input().split())
    l[a-1]+=b
    if l[a-1]==m*(m+1)//2:
        ans.append(a)

print(*ans)
