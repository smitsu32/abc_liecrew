n,m=map(int, input().split())
f=list(map(int, input().split()))

if len(set(f))==len(f):
    print('Yes')
    if n==m:
        print('Yes')
    else:
        print('No')
else:
    print('No')
    if len(set(f))==m:
        print('Yes')
    else:
        print('No')
