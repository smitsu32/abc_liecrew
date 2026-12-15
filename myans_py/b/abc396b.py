from collections import deque
q=int(input())
d=deque()

for i in range(q):
    que=input().split()
    if que[0]=='1':
        d.append(que[1])
    elif que[0]=='2':
        try:
            ans=d.pop()
            print(ans)
        except:
            print(0)
