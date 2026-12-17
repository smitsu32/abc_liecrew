n=int(input())

ans=0
while True:
    if n%2==0:
        n//=2
        ans+=1
    else:
        print(ans)
        exit()
