a=list(map(int, input().split()))
b=list(map(int, input().split()))
c=list(map(int, input().split()))

ans=0
for i in a:
    for j in b:
        for k in c:
            if sorted([i,j,k])==[4,5,6]:
                ans+=1

print(ans/216)
