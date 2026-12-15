n,m=map(int,input().split())
a=set(list(map(int,input().split())))

ans=[]
for i in range(n):
    if i+1 not in a:
        ans.append(i+1)

print(len(ans))
print(*ans)
