# 0
# 5 0 5 
# 4 5 0 5 4
# 3 4 5 0 5 4 3
# 2 3 4 5 0 5 4 3 2
# 1 2 3 4 5 0 5 4 3 2 1 
# if input is 5
n=5
r=n
for i in range(n+1):
    st_val=n-i+1
    for j in range(st_val,n+1):
        print(j,end=" ")
    print(0,end=" ")
    for k in range(n,st_val-1,-1):
        print(k,end=" ")
    print(" ")