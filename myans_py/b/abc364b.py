h,w=map(int,input().split())
si,sj=map(int,input().split())
c=[list(input()) for i in range(h)]
x=input()

si-=1; sj-=1

for i in range(len(x)):
    if x[i]=='L':
        if sj-1>=0:
            if c[si][sj-1]=='.':
                sj-=1
    elif x[i]=='R':
        if sj+1<=w-1:
            if c[si][sj+1]=='.':
                sj+=1
    elif x[i]=='U':
        if si-1>=0: 
            if c[si-1][sj]=='.':
                si-=1
    else:
        if si+1<=h-1:
            if c[si+1][sj]=='.':
                si+=1

print(si+1,sj+1)
