n=int(input())
s=[]
for i in range(n):
    si=input()
    s.append([len(si),si])
s.sort()

for _,j in s:
    print(j,end='')
print()
