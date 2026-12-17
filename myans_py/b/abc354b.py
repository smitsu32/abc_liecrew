n=int(input())
sc=[]
a=0
for i in range(n):
    s,c=input().split()
    sc.append([s,int(c)])
    a+=int(c)

sc=sorted(sc, key=lambda x: x[0])

ans=a%n

print(sc[ans][0])
