n=4
a=(n*2)-1
for i in range(1,a+1):
    for j in range(1,a+1):
        if i==1 or i==a or j==1 or j==a:
            print(n,end=" ")
        elif i==2 or i==a-1 or j==2 or j==a-1:
            print(n-1,end=" ")
        elif i==3 or i==a-2 or j==3 or j==a-2:
            print(n-2,end=" ")
        elif i==4 or i==a-3 or j==4 or j==a-3:
            print(n-3,end=" ")
        else:
            print(" ",end=" ")
    print()
