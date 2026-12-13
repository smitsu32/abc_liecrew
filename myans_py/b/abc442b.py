q=int(input())

vol=0
res=False
for _ in range(q):
    a=int(input())
    if a==1:
        vol+=1
    elif a==2:
        vol=max(vol-1,0)
    else:
        res^=True
    
    if res and vol>=3:
        print('Yes')
    else:
        print('No')
