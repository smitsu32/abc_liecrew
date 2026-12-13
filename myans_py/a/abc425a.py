n=int(input())
ans=0
for i in range(1,1+n):
    if i%2==0:
        ans+=i**3
    else:
        ans-=i**3
print(ans)
