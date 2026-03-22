x=[1,2,2,5,3,1,2,3,4,3,9,5,4,9]
freq_map={i : x.count(i) for i in x}
print(freq_map)

# for item in arr:
#         if item in freq_map:
#             freq_map[item] += 1
#         else:
#             freq_map[item] = 1

x.sort(key=lambda items : freq_map[items],reverse=True)
print(x)
a=list(freq_map)
lst=[]
for i in a:
    s=freq_map[i]
    for j in range(s):
        lst.append(i)
print(sorted(lst))
print(sorted(lst,reverse=True))