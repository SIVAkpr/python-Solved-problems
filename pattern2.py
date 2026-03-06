#           0
#         5 0 5
#       4 5 0 5 4
#     3 4 5 0 5 4 3
#   2 3 4 5 0 5 4 3 2
# 1 2 3 4 5 0 5 4 3 2 1
n=5
start=n
for i in range(n+1):
    for g in range(n-i):
        print(" ",end=" ")
    for j in range(i-1,-1,-1):
        print(n-j,end=" ")
    print(0,end=" ")
    for j in range(i):
        print(n-j,end=" ")
    print()