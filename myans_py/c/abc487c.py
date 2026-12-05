from collections import deque
n=int(input())
a=[list(map(int,input().split())) for i in range(n)]

vec=[[1,0],[0,1],[-1,0],[0,-1]]

ans=[-1]*(n*n) #iに至るまでの個数(r行c列のときr*n+c)
ans[0]=1
d=deque([0])
while d:
    i=d.popleft()
    r,c=i//n,i%n
    for dr,dc in vec:
        nr,nc=r+dr,c+dc
        j=nr*n+nc
        if 0<=nr<n and 0<=nc<n and ans[j]==-1:
            if (nr+nc)%2==1 and a[r][c]>a[nr][nc]:
                ans[j]=ans[i]+1
                d.append(j)
            elif (nr+nc)%2==0 and a[r][c]<a[nr][nc]:
                ans[j]=ans[i]+1
                d.append(j)

print(ans[-1])