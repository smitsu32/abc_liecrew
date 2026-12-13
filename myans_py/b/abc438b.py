n,m=map(int, input().split())
s=list(map(int,input()))
t=list(map(int,input()))

mn=10**18
for i in range(n-m+1):
    ss=s[i:i+m]
    crr=0
    for j in range(m):
        crr+=(s[i+j]-t[j])%10
    mn=min(crr,mn)

print(mn)
