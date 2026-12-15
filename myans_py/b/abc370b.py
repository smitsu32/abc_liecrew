n=int(input())
a=[list(map(int, input().split())) for i in range(n)]

i=0
for j in range(n):
    if i>=j:
        i=a[i][j]-1
    else:
        i=a[j][i]-1
print(i+1)
