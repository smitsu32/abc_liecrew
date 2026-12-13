n,m=map(int,input().split())
ans=[0]*n
for i in range(m):
    ans[i%n]+=1

for i in range(n):
    print(ans[i])
