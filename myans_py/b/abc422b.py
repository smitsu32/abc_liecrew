h,w=map(int, input().split())
s=[input() for i in range(h)]

vec=[[1,0],[-1,0],[0,1],[0,-1]]
for i in range(h):
    for j in range(w):
        if s[i][j]=='.': continue
        
        cnt=0
        for di,dj in vec:
            ni,nj=i+di,j+dj
            if 0<=ni<h and 0<=nj<w and s[ni][nj]=='#':
                cnt+=1
        if not (cnt==2 or cnt==4):
            print('No')
            exit()
print('Yes')
