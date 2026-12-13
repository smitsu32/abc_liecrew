x,y,l,r,a,b=map(int, input().split())

ans=0
for i in range(24):
    if a<=i and i<b:
        if l<=i<r:
            ans+=x
        else:
            ans+=y
print(ans)
