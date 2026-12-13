n=int(input())
a=list(map(int,input().split()))

ans=[0]*3
for i in range(n):
    a[i]%=1000
    a[i]=(1000-a[i])%1000
    j=0
    while a[i]>0:
        ans[j]+=a[i]%10
        a[i]//=10
        j+=1
print(*ans)
