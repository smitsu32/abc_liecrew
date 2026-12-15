a=list(map(int, input().split()))
a.sort()
b=set(a)

if len(b)==2 and (a[0]==a[1]==a[2] or a[1]==a[2]==a[3] or (a[0]==a[1] and a[2]==a[3])):
    print('Yes')
else:
    print('No')
