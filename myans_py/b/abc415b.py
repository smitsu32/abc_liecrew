s=input()
sh=[]
for i in range(len(s)):
    if s[i]=='#':
        sh.append(i)

for i in range(len(sh)//2):
    print(sh[2*i]+1,',',sh[2*i+1]+1,sep='')
