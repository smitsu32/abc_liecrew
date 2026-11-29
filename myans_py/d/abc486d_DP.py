n=int(input())
lp=[list(map(int,input().split())) for i in range(n)]
INF=10**18

# dp[i][j]:i番目まででレベルj+1のときの最小体力
dp=[[INF]*(n+1) for i in range(n+1)]
dp[0][0]=0
for i in range(n): #lp: [レベル,HP]
    for j in range(n):
        if dp[i][j]==INF:
            continue
        
        if i<n-1: #たおさない
            dp[i+1][j]=min(dp[i+1][j],dp[i][j])
        if lp[i][0]<=j+1: #たおす
            dp[i+1][j+1]=min(dp[i+1][j+1],dp[i][j]+lp[i][1])

ans=min(dp[-1])
if ans!=INF:
    print(ans)
else:
    print(-1)