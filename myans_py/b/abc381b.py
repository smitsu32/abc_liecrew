from collections import defaultdict
s=input()
n=len(s)

if n%2==1:
    print('No')
    exit()

f=True
d=defaultdict(int)
for i in range(n//2):
    d[s[2*i]]+=1
    d[s[2*i+1]]+=1
    if s[2*i]!=s[2*i+1]:
        f=False
        break

for k,v in d.items():
    if v!=2:
        f=False
        break

print('Yes' if f else 'No')
