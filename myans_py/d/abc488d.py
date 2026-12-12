n=int(input())
p=list(map(int,input().split()))
for i in range(n): p[i]-=1

#全員がループにはいったら合流状態はかわらない->最悪のn回以上動かして比較
for i in range(20): #2**20>n
    pp=[0]*n
    for j in range(n):
        pp[j]=p[p[j]] #2回移動 j->p[j]->p[p[j]]
    p=pp

cnt=[0]*n
for i in range(n):
    cnt[p[i]]+=1

ans=0 #組のえらびかた
for i in range(n):
    ans+=cnt[i]*(cnt[i]-1)//2
print(ans)