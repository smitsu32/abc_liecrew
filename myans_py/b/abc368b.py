n=int(input())
a=list(map(int,input().split()))

c=0
while True:
    c+=1
    a=sorted(a,reverse=True)
    a[0]-=1
    a[1]-=1
    if sum(a)==max(a):
        break

print(c)
