#解説AC:0or1の最長区間だけ残す
for _ in range(int(input())):
    n=int(input())
    s=input()
    
    ans=10**18
    for i in ['0','1']: #どちらを残すか
        mx,now=0,0
        for j in s:
            if i==j:
                now+=1
                mx=max(mx,now)
            else:
                now=0
        
        cnt=s.count(i)
        ans=min(ans,2*(cnt-mx)+(n-cnt)) #(残す方で変えるやつ)*2 + (消すやつ)
        
    print(ans)