for _ in range(int(input())):
    n,m,k=map(int,input().split())
    s=input()
    g=[[] for i in range(n)]
    for i in range(m):
        a,b=map(int,input().split())
        g[a-1].append(b-1)

    #解説AC:後ろからDP
    dp=[[False]*n for i in range(2*k+1)] #i番目に位置jでaliceは必勝か
    for i in range(n): #初期値
        if s[i]=='A':
            dp[2*k][i]=True
    
    for i in range(2*k-1,-1,-1): #手番
        for u in range(n): #前位置
            if i%2==0: #Alice
                f=False
                for v in g[u]:
                    if dp[i+1][v]:
                        f^=1
                        break
            else: #Bob
                f=True
                for v in g[u]:
                    if not dp[i+1][v]:
                        f^=1
                        break
            dp[i][u]=f
    
    if dp[0][0]:
        print('Alice')
    else:
        print('Bob')