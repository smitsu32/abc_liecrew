x,y=input().split()

a=[]
l=["Ocelot", "Serval", "Lynx"]
for i in (x,y):
    for j in range(3):
        if i==l[j]:
            a.append(j+1)
            break

if a[0]>=a[1]:
    print('Yes')
else:
    print('No')
