from collections import deque
n=int(input())
g=[[] for i in range(n)]
for i in range(n-1):
    a,b=map(int,input().split())
    g[a-1].append((b-1,i)) #i:辺番号
    g[b-1].append((a-1,i))

#解説AC: BFSで子から親にサイズを伝搬
pa,pae=[0]*n,[0]*n #親番号、親に向かう辺番号
pa[0]=-1 #なし

visited=[] #親ー＞子のルート
q=deque([0])
while q: #親番号記録用BFS
    v=q.popleft()
    visited.append(v)
    for u,i in g[v]:
        if u!=pa[v]:
            pa[u],pae[u]=v,i
            q.append(u)

size=[1]*n
for v in visited[::-1]: #子からたどってサイズを出す
    if pa[v]!=-1:
        size[pa[v]]+=size[v] #根以外のサイズ

ans=[0]*n
for v in visited[1:]: #根(visited[0])は分割しないので除外
    i=pae[v]+1 #辺番号(1-indexed)
    if size[v]*2>n: #サイズが過半ならi足す
        ans[v]+=i
    else:
        ans[0]+=i #全頂点に足す
        ans[v]-=i #->少ない方だけ減らす

for v in visited[1:]: #伝搬
    ans[v]+=ans[pa[v]]
print(*ans)