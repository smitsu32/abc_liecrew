n=int(input())
s=[input() for _ in range(n)]

t=set()
for i in range(n):
    for j in range(n):
        if i!=j:
            ti=s[i]+s[j]
            t.add(ti)

print(len(t))
