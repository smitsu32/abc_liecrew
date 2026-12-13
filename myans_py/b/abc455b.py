h,w=map(int, input().split())
s=[input() for i in range(h)]

ans=0
for di in range(h):
    for dj in range(w):
        for ei in range(di,h):
            for ej in range(dj,w):
                t=[]
                for i in range(di,ei+1):
                    t.append(s[i][dj:ej+1])
                rt=[row[::-1] for row in t[::-1]]
                if t==rt:
                    ans+=1
print(ans)
