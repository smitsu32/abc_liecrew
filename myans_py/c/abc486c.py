n,k=map(int,input().split())
s=input()

ans=0
for i in range(k):
    l=s[i::k]
    f=False
    for j in range(len(l)):
        if f:
            if l[j]=='o':
                continue
            else:
                ans+=1
                f=False
        else:
            if l[j]=='o':
                f=True
    if f:
        ans+=1

print(ans)