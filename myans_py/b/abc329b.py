n=int(input())
a=list(map(int,input().split()))
b=sorted(list(set(a)))
print(b[-2])
