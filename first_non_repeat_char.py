s="swiss"
freq={}
for i in s:
    freq[i]=freq.get(i,0)+1
print(freq)
for i in freq:
    if freq[i]==1:
        print(i)
        break