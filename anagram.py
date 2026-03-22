s1 = "listen"
s2 = "silent"

if sorted(s1.lower())==sorted(s2.lower()):
    print("IT is anagaram")
else:
    print("Not an anagram")

#another method
freq={}
for i in s1:
    freq[i]=freq.get(i,0)+1
for j in s2:
    if j in freq:
        freq[j]-=1
    else:
        print("It is not an anagram")
        exit()

for values in freq.values():
    if values!=0:
        print("Not an anagram")
        break
else:
    print("It is anagram")
    