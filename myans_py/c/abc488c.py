n=int(input())
s=input()

mx,cnt=0,0
o=s.count('1')
for i in range(o):
    if s[i]=='1':
        cnt+=1
        mx+=1
for i in range(n-o):
    if s[i]=='1':
        cnt-=1
    if s[i+o]=='1':
        cnt+=1
    mx=max(mx,cnt)

print(o-mx)