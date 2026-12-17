n=int(input())
s=[input() for i in range(n)]

f=0
for i in range(n):
    if s[i]=='sweet':
        f+=1
        if f==2 and i!=n-1:
            print('No')
            exit()
    else:
        f=0
print('Yes')
