def permu(a,size):
    if size==1:
        print(tuple(a)) 
    for i in range(size):
        permu(a,size-1)
        if size%2==1:
            a[0],a[size-1]=a[size-1],a[0]
        else:
            a[i],a[size-1]=a[size-1],a[i]
s={1,2,3}
a=[1,2,3]
permu(a,len(a))