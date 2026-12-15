n,m=map(int, input().split())

taro=[False]*n
for i in range(m):
    a,b=input().split()
    a=int(a)-1
    if not taro[a] and b=='M':
        print('Yes')
        taro[a]=True
    else:
        print('No')
