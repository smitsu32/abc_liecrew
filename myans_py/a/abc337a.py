n=int(input())
ax,ay=0,0
for i in range(n):
    x,y=map(int,input().split())
    ax+=x
    ay+=y

if ax>ay:
    print('Takahashi')
elif ax<ay:
    print('Aoki')
else:
    print('Draw')
