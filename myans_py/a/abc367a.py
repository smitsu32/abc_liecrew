a,b,c=map(int,input().split())

if b>c: c+=24

if b<a<=c or b<a+24<=c:
    print('No')
else:
    print('Yes')
