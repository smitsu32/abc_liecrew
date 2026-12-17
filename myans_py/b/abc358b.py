from collections import deque
n,a=map(int,input().split())
t=list(map(int,input().split()))
e=0
for i in range(n):
    if t[i]>=e:
        print(t[i]+a)
        e=t[i]+a
    else:
        print(e+a)
        e+=a
