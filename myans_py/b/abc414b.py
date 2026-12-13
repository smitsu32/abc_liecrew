n=int(input())
ans=[]

C,L=[],[]
for i in range(n):
    ci,li=input().split()
    C.append(ci)
    L.append(int(li))

length=0
for i in range(n):
    c,l=C[i],L[i]
    length += l
    if length > 100:
        print("Too Long")
        exit()
    ans.append(c*l)

print("".join(ans))
