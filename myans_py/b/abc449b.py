h,w,q=map(int, input().split())

ph,pw=h,w
for i in range(q):
    qu,x=map(int, input().split())
    if qu==1:
        print(x*pw)
        ph-=x
    else:
        print(ph*x)
        pw-=x
