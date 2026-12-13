n,x=input().split()
n=int(n)
s=[input() for i in range(n)]

for i in range(n):
    for j in range(len(s[i])):
        if ord('A')+j==ord(x) and s[i][j]=='o':
            print('Yes')
            exit()
print('No')
