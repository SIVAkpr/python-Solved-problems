a=[1,2,3,4,5]
d=4
i=0
l=len(a)
while(d!=0):
    temp=a[0]
    for i in range(l-1):
        a[i]=a[i+1]
    a[l-1]=temp
    d=d-1
print(a)
    
