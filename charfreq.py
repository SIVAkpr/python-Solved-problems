s="apple"
dit={}
for i in s:
    if i in dit:
        dit[i]+=1
    else:
        dit[i]=1
print(dit)