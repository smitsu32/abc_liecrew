# z-array:Sのi番目から始めて Sの先頭から何文字目まで一致しているか
# https://qiita.com/t_fuki/items/e682238dda6ad832ce05
from atcoder.string import z_algorithm

#解説AC：z-algorithm
for _ in range(int(input())):
    a,b=input(),input()
    n,m=len(a),len(b)
    
    z=z_algorithm(b+a+a) #BとAの連結の接頭辞が等しい所があるかを探すための配列
    
    ans=0
    for i in range(n,2*n): #a+aについて探索
        if z[i]>=n: #z[i]:bと左シフトaが等しい接頭辞の長さ
            print(i-n)
            break
    else:
        print(-1)