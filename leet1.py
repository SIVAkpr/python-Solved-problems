nums=[1,1,1,2]
if not nums:
    print(0)
K = 1
for i in range(1, len(nums)):
    if nums[i] != nums[i - 1]:
        nums[k] = nums[i]
        k += 1
        print(k)
