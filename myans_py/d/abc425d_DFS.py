h,w=map(int,input().split())
s=[input() for i in range(h)]

f=[[False]*w for i in range(h)]
d=[]
for i in range(h):
    for j in range(w):
        if s[i][j]=='#':
            f[i][j]=True
            d.append((i,j))

#解説AC：見るのは前回黒になったとこだけ
vec=[[1,0],[-1,0],[0,1],[0,-1]]
while d:
    nd=set() #候補
    nnd=[]
    for i,j in d: #重複塗りのTLE防止
        for di,dj in vec:
            ni,nj=i+di,j+dj
            if 0<=ni<h and 0<=nj<w and not f[ni][nj] and (ni,nj) not in nd:
                nd.add((ni,nj))
                cnt=0
                for ddi,ddj in vec: #隣接黒が1個か
                    nni,nnj=ni+ddi,nj+ddj
                    if 0<=nni<h and 0<=nnj<w and f[nni][nnj]:
                        cnt+=1
                if cnt==1:
                    nnd.append((ni,nj))
    for i,j in nnd: #2連続探索防止
        f[i][j]=True
    d=nnd

ans=0
for i in range(h):
    for j in range(w):
        if f[i][j]: ans+=1
print(ans)