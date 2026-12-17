rgb=list(map(int, input().split()))
c=input()
cl=['Red','Green','Blue']

mn=10**18
for i in range(3):
    if cl[i]!=c:
        mn=min(mn,rgb[i])
print(mn)
