n=int(input())
c=[]
for i in range(n-1):
    li=list(map(int, input().split()))
    c.append(li)

for i in range(n-2):
    for j in range(i+1,n-1):
        for k in range(j+1,n):
            if c[i][k-1-i]>c[i][j-1-i]+c[j][k-1-j]:
                print('Yes')
                exit()
print('No')
