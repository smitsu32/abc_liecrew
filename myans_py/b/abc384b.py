n,r=map(int,input().split())
s,a=[0]*n,[0]*n
for i in range(n):
    s[i],a[i]=map(int,input().split())

for i in range(n):
    if s[i]==2 and 1200<=r<2400:
        r+=a[i]
    elif s[i]==1 and 1600<=r<2800:
        r+=a[i]

print(r)
