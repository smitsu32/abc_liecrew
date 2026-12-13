n,m=map(int, input().split())
l=[[] for i in range(m)]
for i in range(n):
    a,b=map(int, input().split())
    l[a-1].append(b)

for dl in l:
    print(sum(dl)/len(dl))
