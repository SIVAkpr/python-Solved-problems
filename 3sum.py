n=[-1,0,1,2,-1,-4]
b=[]
i=0
j=i+1
k=j
print(len(n))
while(i<(len(n)-2)):
    k=k+1
    print(i,j,k)
    if(k==len(n)):
        j=j+1
        k=j
        # print(k,j)
    if((n[i]+n[j]+n[k])==0):
        a=[n[i],n[j],n[k]]
        a.sort()
        if(a not in b):
            b.append(a)
    if(j==(len(n)-1)):
        i=i+1
        j=i+1
    if(i==(len(n)-2)):
        break
print(b)