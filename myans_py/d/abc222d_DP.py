n=int(input())
a,b=list(map(int,input().split())),list(map(int,input().split()))
MOD=998244353

# 解説AC:累積和としてDP
w=3001
dp=[[0]*w for i in range(n)] #i番目までで最終値jの通り数
for i in range(a[0],b[0]+1): #初期化
    dp[0][i]=1

for i in range(1,n):
    tmp=0 #更新用
    for j in range(w):
        tmp=(tmp+dp[i-1][j])%MOD
        if a[i]<=j<=b[i]:
            dp[i][j]=tmp

print(sum(dp[-1])%MOD)