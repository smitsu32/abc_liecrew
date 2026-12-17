l=[]
for i in range(1,21):
    tmp=1
    for _ in range(i):
        tmp*=i
    if tmp>10**18:
        break
    l.append(tmp)

b=int(input())
for i in range(len(l)):
    if l[i]==b:
        print(i+1)
        exit()
print(-1)
