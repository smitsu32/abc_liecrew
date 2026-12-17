s=input()

ran=[]
cur,ns=0,s[0]
for i in s:
    if ns!=i:
        ran.append(ns)
        cur,ns=1,i
    else:
        cur+=1
ran.append(ns)

if ran in [['A'], ['B'], ['C'],['A', 'B'], ['A', 'C'], ['B', 'C'],['A', 'B', 'C']]:
    print('Yes')
else:
    print('No')
