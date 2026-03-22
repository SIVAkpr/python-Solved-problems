nums=["111","011","001"]
l=[]
for i in range(len(nums)):
    if nums[i][i]=='0':
        l.append('1')
    else:
        l.append('0')
print(''.join(l))  #'000' is not in nums