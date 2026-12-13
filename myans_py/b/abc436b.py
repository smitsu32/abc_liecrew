n=int(input())

g=[[0]*n for i in range(n)]
x,y,i=0,n//2,1
g[x][y]=i
while i<n**2:
    i+=1
    if g[(x-1)%n][(y+1)%n]==0:
        g[(x-1)%n][(y+1)%n]=i
        x,y=(x-1)%n,(y+1)%n
    else:
        g[(x+1)%n][y]=i
        x=(x+1)%n

for i in g:
    print(*i)
