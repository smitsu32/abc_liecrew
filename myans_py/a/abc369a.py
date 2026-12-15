a,b=map(int,input().split())
if a>b: a,b=b,a

if a==b:
    print(1)
elif (b-a)%2==0:
    print(3)
else:
    print(2)
