b,r=map(int,input().split())
ans=30*30
ans-=30*b

b=30-b
ans-=b*r

print(ans)
