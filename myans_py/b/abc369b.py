n=int(input())
l,r=-1,-1

ans=0
for i in range(n):
    a,s=input().split()
    if s=='L':
        if l!=-1:
            ans+=abs(int(a)-l)
        l=int(a)
    else:
        if r!=-1:
            ans+=abs(int(a)-r)
        r=int(a)

print(ans)
