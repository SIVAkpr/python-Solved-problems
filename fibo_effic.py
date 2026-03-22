n=int(input("Enter a no.: "))
def fibo_mem(n,memo={}):
    if n in memo:
        return memo[n]
    if n<=1:
        return n
    memo[n]=fibo_mem(n-1,memo)+fibo_mem(n-2,memo)
    return memo[n]
def fibo(n):
    if n<=1:
        return 1
    # mem={}
    return fibo(n-1)+fibo(n-2)
def fibo_iter(n):
    a,b=0,1
    for i in range(n):
        a,b=b,a+b
    return a
print(fibo(n))
# print(fibo_iter(n))
print(fibo_mem(n))