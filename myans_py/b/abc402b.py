from collections import deque
d=deque()
for _ in range(int(input())):
    q=list(map(int, input().split()))
    if q[0]==1:
        d.append(q[1])
    else:
        ans=d.popleft()
        print(ans)
