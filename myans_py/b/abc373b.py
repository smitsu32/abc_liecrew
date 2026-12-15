s=list(input())
l=[0]*26
for i in range(len(s)):
    l[ord(s[i])-65]=i

a=0
for i in range(1,26):
    a+=abs(l[i]-l[i-1])
print(a)
