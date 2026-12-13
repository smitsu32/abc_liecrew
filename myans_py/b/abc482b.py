s=[input() for i in range(5)]
h,w,c=[0]*5,[0]*5,[0]*2
for i in range(5):
    for j in range(5):
        if s[i][j]=='o':
            h[i]+=1; w[j]+=1
for i in range(5):
    if s[i][i]=='o': c[0]+=1
    if s[4-i][4-i]=='o': c[1]+=1
mx=max(max(h),max(w),max(c))
print(5-mx)
