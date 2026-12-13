n,m=map(int,input().split())
s=set(input())
t=set(input())
for _ in range(int(input())):
    q=input()
    fs,ft=True,True
    for i in q:
        if i not in s:
            fs=False
        if i not in t:
            ft=False
    
    if fs and ft:
        print('Unknown')
    elif ft:
        print('Aoki')
    else:
        print('Takahashi')
