from functools import lru_cache

x,y=map(int, input().split())

def f2(i):
    if i==1:
        return x
    elif i==2:
        return y
    else:
        return f1(f2(i-1)+f2(i-2))

def f1(i):
    return int(str(i)[::-1])

print(f2(10))
