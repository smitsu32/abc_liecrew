n,s=map(int, input().split())
t=list(map(int, input().split()))

crr=0
for i in range(n):
    if t[i]-crr<=s:
        crr=t[i]
    else:
        print('No')
        exit()
print('Yes')
