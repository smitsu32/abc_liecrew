n=int(input())
a=list(map(int,input().split()))

ans=0
for i in range(n):
    for j in range(i+1,n):
        now=sum(a[i:j+1])
        f=True
        for k in range(i,j+1):
            if now%a[k]==0:
                f=False
        if f:
            ans+=1

print(ans)
