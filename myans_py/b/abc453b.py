t,x=map(int, input().split())
a=list(map(int, input().split()))

ans=[[0,a[0]]]
for i in range(1,t+1):
    if abs(ans[-1][1]-a[i])>=x:
        ans.append([i,a[i]])

for i in ans:
    print(*i)
