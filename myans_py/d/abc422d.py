n,k=map(int,input().split())

#解説AC:逆にアンバランス1以下になるよう分割
# 7->3,4->1,2 2,2
ans=[k]
for i in range(n):
    na=[]
    for ai in ans:
        na.append(ai//2)
        na.append(ai-ai//2)
    ans=na

cnt=0
for i in range(len(ans)//2):
    cnt=max(cnt,abs(ans[2*i]-ans[2*i+1]))

print(cnt)
print(*ans)