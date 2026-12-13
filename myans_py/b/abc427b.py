from functools import lru_cache
n=int(input())

@lru_cache(None)
def f(n):
    d=0
    while n:
        d+=n%10
        n//=10
    return d

ans=1
for i in range(n-1):
    ans+=f(ans)

print(ans)
