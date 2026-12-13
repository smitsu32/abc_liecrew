n=int(input())
a=list(map(int,input().split()))

a=set(a)
a=sorted(list(a))
print(len(a))
print(*a)
