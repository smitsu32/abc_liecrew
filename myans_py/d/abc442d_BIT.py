from atcoder.fenwicktree import FenwickTree
n,q=map(int,input().split())
a=list(map(int,input().split()))
ft=FenwickTree(n)
for i in range(n):
    ft.add(i,a[i])

for _ in range(q):
    qu=list(map(int,input().split()))
    if qu[0]==1:
        x=qu[1]-1
        ft.add(x,a[x+1]-a[x])
        ft.add(x+1,-(a[x+1]-a[x]))
        a[x],a[x+1]=a[x+1],a[x]
    else:
        l,r=qu[1]-1,qu[2]
        print(ft.sum(l,r))