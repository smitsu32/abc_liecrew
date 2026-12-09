from collections import defaultdict
n,m,c=map(int,input().split())
a=list(map(int,input().split()))

cnt=defaultdict(int) #各地点の人数
for i in a:
    cnt[i]+=1
    cnt[i+m]+=1
b=sorted(cnt) #各人地点の人数(mだとTLEだからkで考えるため)
k=len(cnt)//2

#解説AC：尺取り法
sc=[0]*k #各位置の人(人番号)のスコア
r,now=0,0 #次の人番号、今の人数
for l in range(k):
    while now<c:
        now+=cnt[b[r]]
        r+=1
    sc[l]=now
    now-=cnt[b[l]]

ans=0
for i in range(k):
    ans+=(b[i+1]-b[i])*sc[(i+1)%k]
print(ans)