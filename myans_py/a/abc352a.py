n,x,y,z = map(int, input().split())
[print("Yes") if z < max(x,y) and z > min(x,y) else print("No")]
