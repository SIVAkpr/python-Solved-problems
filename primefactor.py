num=24 #1,2,3,4,6.   2,3
for i in range(1,num+1) :
    for j in range(i):
        #print(i*j==12)
        if(i*j==num):
            #print(j)
            if(i==2 or i==3):
                print(i)
            if(j==3 or j==2):
                print(j)
            if (j%2!=0) and (j%3!=0):
                print(j,end=" ")
            if (i%2!=0) and (i%3!=0):
                print(i,end=" ")