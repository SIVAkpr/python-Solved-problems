x=[1,2,2,2,3,4,3,5,5,4,9]
dit={}
for i in x:
    dit[i]=dit.get(i,0)+1
print(dit)

lst=[]
for keys in dit:
    lst.append(keys)
print(lst)