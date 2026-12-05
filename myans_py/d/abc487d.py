n,m=map(int,input().split())
s=[tuple(map(int,input().split())) for i in range(n)]
t=[tuple(map(int,input().split())) for i in range(m)]

if s==t:
    print(1)
    print(0,0)
    exit()

# 全範囲を覆うにはTの一番離れてるとこに2枚張るのががよさそう
smn,smx,tmn,tmx=min(s),max(s),min(t),max(t)
d=[[tmn[0]-smn[0],tmn[1]-smn[1]],[tmx[0]-smx[0],tmx[1]-smx[1]]] #差分 (行,列)

st=set()
for dr,dc in d: #差分ごとにsを動かし保管
    for r,c in s:
        nr,nc=r+dr,c+dc
        st.add((nr,nc))

if st==set(t):
    print(2)
    for dr,dc in d:
        print(dr,dc)
else:
    print(-1)