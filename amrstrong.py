q=n=153
b=0
while(n!=0):
    a=n%10
    b=b+(a**3)
    n=n//10
    print(b)
if q==b:
    print("Given is an amrstrong")
else:
    print("Not an amrstrong")