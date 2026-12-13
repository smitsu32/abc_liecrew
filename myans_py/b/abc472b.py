n=int(input())
l=list(map(int, input().split()))
s0,s1=0,sum(l)

ans=abs(s0-s1)
for i in range(n-1):
    s0+=l[i]
    s1-=l[i]
    ans=min(ans,abs(s0-s1))
print(ans)
