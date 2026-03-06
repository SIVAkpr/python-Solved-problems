s="PAYPALISHIRING"
s="ABCD"
numRows=3
row=numRows
mat=[[] for _ in range(row)]

l=len(s)
a=0
r=0
while(l!=0):
    l=l-1
    if(r<row):
        mat[r].append(s[a])
        a=a+1
        r=r+1
    elif(r==(row)):
        r=r-1
        if(r==0):
            r=r+1
        while(r!=0):
            r=r-1
            print(mat)
            if(a==len(s)):
                break
            mat[r].append(s[a])
            a=a+1
        r=r+1
    if(a==len(s)):
        break
print(mat)
#PINALSIGYAHRPI
rst=""
for i in mat:
    for j in i:
        rst=rst+j
print(rst=="PINALSIGYAHRPI")
print(rst=="ABCD")