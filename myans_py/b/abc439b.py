n=int(input())

def f(n):
    ans=0
    n=str(n)
    for i in n:
        i=int(i)
        ans+=i**2
    return ans

m=n
visited=set()
visited.add(m)
while True:
    m=f(m)
    if m==1:
        print('Yes')
        exit()
    if m in visited:
        print('No')
        exit()
    
    visited.add(m)
