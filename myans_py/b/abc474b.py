n=int(input())
p=list(map(int, input().split()))

for i in range(n//10+1):
    l=p[i*10:min(n,(i+1)*10)]
    l.sort()
    if l!=[10*i+(j+1) for j in range(min(10,len(l)))]:
        print('No')
        exit()
print('Yes')
