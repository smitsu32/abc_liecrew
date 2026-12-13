n=int(input())
a=set(map(int,input().split()))
x=int(input())

if x in a:
    print('Yes')
else:
    print('No')
