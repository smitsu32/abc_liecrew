n=int(input())
s=[input() for _ in range(n)]

ans=0
for i in s:
    if i=='Takahashi':
        ans+=1

print(ans)
