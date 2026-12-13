a,b=map(int, input().split())
if a%b>b//2:
    print(a//b+1)
else:
    print(a//b)
