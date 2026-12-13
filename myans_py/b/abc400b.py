n,m=map(int, input().split())

crr=0
for i in range(m+1):
    crr+=n**i

print(crr if crr<=10**9 else 'inf')
