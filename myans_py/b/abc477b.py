n,d=map(int,input().split())
x=list(map(int,input().split()))

ans=[]
for i in range(n):
    f=True
    for j in range(n):
        if i==j: continue
        if abs(x[i]-x[j])<d:
            f=False
            break
    if f:
        ans.append(i+1)
print(len(ans))
print(*ans)
