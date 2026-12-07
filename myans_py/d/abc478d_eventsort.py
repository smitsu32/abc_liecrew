n,q=map(int,input().split())

#解説AC:イベントソート
e=[]
for i in range(q):
    l,r,x=map(int,input().split())
    e.append([l-1,x,1]) #位置(=時間)、値、+-1
    e.append([r,x,-1])
e.sort()

cnt,ans=[0]*(q+1),[0]*n #値iの重なり数、時間tの種類数
now,ai=0,0 #今のt、今の種類数
#時間を進めつつ変動を処理
for t,x,v in e:
    while now<t: #種類変わらない→今の種類ai
        ans[now]=ai
        now+=1
    
    if cnt[x]==0: #0から増えた→種類ai+=1
        ai+=1
    cnt[x]+=v #+-1
    if cnt[x]==0: #0に減る→種類-=1
        ai-=1

print(*ans)