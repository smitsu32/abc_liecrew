h,w=map(int, input().split())

g=[[0]*w for i in range(h)]
vec=[[1,0],[-1,0],[0,1],[0,-1]]

for i in range(h):
    for j in range(w):
        for di,dj in vec:
            ni,nj=i+di,j+dj
            if 0<=ni<h and 0<=nj<w:
                g[i][j]+=1

for i in g:
    print(*i)
