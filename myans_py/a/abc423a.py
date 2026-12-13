x,c=map(int, input().split())
ans=0
for i in range(x//1000+3):
    i*=1000
    if i*(1000+c)<=x*1000:
        ans=i
    else:
        print(ans)
        exit()
