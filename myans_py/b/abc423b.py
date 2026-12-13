n=int(input())
l=list(map(int,input().split()))

ans=[False]*(n+1)
ans[0]=True
ans[n]=True
for i in range(n):
    if l[i]==0:
        ans[i+1]=True
    else:
        break

for i in range(n-1,-1,-1):
    if l[i]==0:
        ans[i]=True
    else:
        break

cnt=0
for i in range(n+1):
    if not ans[i]:
        cnt+=1
print(cnt)
# print(ans)
