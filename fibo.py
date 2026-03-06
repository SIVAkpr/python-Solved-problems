#(0,1,1,2,3,5,8,13,21,\dots \)
def fibo(n):
    a,b=0,1
    for i in range(n):
        print(a,end=" ")
        a,b=b,a+b
    
n=5
fibo(n)
