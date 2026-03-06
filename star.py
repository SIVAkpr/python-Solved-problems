n=4
a=n*2
for i in range(0,n):
    for j in range(i,n-1):
        print(" ",end="")
    for k in range(1,i+2):
        print(k,end="")
        f=k
    for l in range(k-1,0,-1):
        print(l,end="")
    print()