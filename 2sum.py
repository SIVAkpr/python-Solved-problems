arr = [2, 7, 11, 15,-2]
t = 9
seen={}
for num in arr:
    complement=t-num
    if complement in seen:
        print(complement,num)
    seen[num]=True