t=52
a=[26,3,26,7]
l=len(a)
for x in range(l):
    ans = 0
    lst = []
    for i in range(x, l):
        ans += a[i]
        lst.append(i)
        if ans == t:
            print([lst[0]+1,lst[-1]+1])
            break
        elif ans > t:
            break
    lst=[]
print(lst,"hi")
if not lst:
    print(-1)