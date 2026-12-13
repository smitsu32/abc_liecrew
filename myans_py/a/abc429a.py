n,m=map(int,input().split())
m-=1

for i in range(n):
    if i>m:
        print('Too Many Requests')
    else:
        print('OK')
