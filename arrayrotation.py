x=[1,2,3,4,5] #by on position
y=x.pop(0)
x.append(y)
print(x)

x=[1,2,3,4,5]
k=2
l=k%len(x)
l=k
right=x[-l:]+x[:-l]
left=x[l:]+x[:l]
print(right,left)