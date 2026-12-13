h,w=map(int, input().split())
g=[['.']*w for i in range(h)]

for i in range(h):
    for j in range(w):
        if i in (0,h-1) or j in (0,w-1):
            g[i][j]='#'

for i in g:
    print(''.join(i))
