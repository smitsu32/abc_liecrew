# 解説+AI AC（事後提出用）
# 無限等比級数の公式から A/(1-1/2)=2A 以下
# 参照 https://hooktail.sub.jp/mathInPhys/infGeoProgres/

a,b=map(int,input().split())
if a==b:
    print(1)
    exit()

if 2*a<=b:
    print(-1)
else:
    sm,tmp,cnt=a,a,1
    while True:
        cnt+=1
        tmp*=0.5
        sm+=tmp
        if sm>=b:
            print(cnt)
            exit()