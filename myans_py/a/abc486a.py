n=int(input())
s=input()
al=['Alpha','Bravo','Charlie']

ans=[]
for i in range(n):
    ans.append(al[ord(s[i])-ord('A')])
print(*ans)
