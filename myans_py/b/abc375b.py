from decimal import Decimal
n=int(input())

ans=0
dx,dy=0,0
for i in range(n):
    x,y=map(int, input().split())
    ans+=Decimal(((dx-x)**2+(dy-y)**2)**0.5)
    dx,dy=x,y
ans+=Decimal((x**2+y**2)**0.5)

print(ans)
