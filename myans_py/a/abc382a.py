n,d=map(int, input().split())
s=input()

ans=0
for i in range(n):
    if s[i]=='@':
        ans+=1

ans=n-ans
ans+=d
print(ans)
