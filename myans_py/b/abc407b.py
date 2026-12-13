from decimal import Decimal

x,y=map(int, input().split())
c1,a=0,0
for i in range(1,7):
    for j in range(1,7):
        if i+j>=x or abs(i-j)>=y:
            c1+=1
        a+=1

print(Decimal(c1/a))
