#sum and avg
n=int(input("enter total no.: "))
sum1=0
count=0
for i in range(1,n+1):
   a=int(input(f"Enter{i} no.: "))
   sum1=a+sum1
   count=count+1
print(sum1)
print("avg= ",(sum1/count))