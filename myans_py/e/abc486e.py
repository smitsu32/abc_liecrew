from collections import defaultdict
for _ in range(int(input())):
    n,m=map(int,input().split())
    g=defaultdict(list) #重みが10**9まであるから
    for i in range(m):
        u,v,c=map(int,input().split())
        g[c].append((u,v)) #[コスト]→辺
    
    ans=0
    cst=[0]*(n+1) #頂点i通過時の重み
    for c,uv in sorted(g.items()): #コスト小さい順に見る
        csti=[] #(後,コスト)
        for u,v in uv:
            csti.append((v,c+cst[u]))
            csti.append((u,c+cst[v]))

        for v,cstii in csti: #更新しつつ答え出す
            cst[v]=max(cst[v],cstii)
            ans=max(ans,cst[v])
    print(ans)