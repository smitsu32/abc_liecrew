h,w,x,y=map(int,input().split())
s=[list(input()) for _ in range(h)]
t=input()

n=len(t)
x-=1; y-=1
visit=set()
visit.add((x,y))

p=set()
p.add('@')
p.add('.')

ans=0
if s[x][y]=='@': ans+=1

for i in range(n):
    if t[i]=='U' and 0<=x-1 and s[x-1][y] in p:
        x-=1
    elif t[i]=='D' and x+1<h and s[x+1][y] in p:
        x+=1
    elif t[i]=='L' and 0<=y-1 and s[x][y-1] in p:
        y-=1
    elif t[i]=='R' and y+1<w and s[x][y+1] in p:
        y+=1
    
    if (x,y) not in visit and s[x][y]=='@':
        ans+=1
    visit.add((x,y))
    # print((x+1,y+1))

print(x+1,y+1,ans)
