from atcoder.fenwicktree import FenwickTree #とりあえず部分和はフェニック木
from collections import defaultdict
n,k=map(int,input().split())
a=list(map(int,input().split()))
s=[0]
for i in range(n):
    s.append(s[-1]+a[i])

ok,ng=0,10**9+2
while abs(ok-ng)>1:
    mid=(ok+ng)//2 #k個以下となる数xの候補
    
    ss=s[:] # 累積和からmid引く
    for i in range(n+1):
        ss[i]-=i*mid
    sss=sorted(list(set(ss))) #座標圧縮
    m=len(sss)
    
    d=defaultdict(int) #小さい順に順番つける
    for i in range(m):
        d[sss[i]]=i
    f=FenwickTree(m)
    
    cnt=0
    for i in range(n+1):
        cnt+=f.sum(d[ss[i]]+1,m) #ss[i]より大きいものを数えたい
        f.add(d[ss[i]],1) #今の数を追加
    
    if cnt<k:
        ok=mid
    else:
        ng=mid
print(ok)