#check prime
a=int(input("no.:"))
for i in range(1,a):
   if a==1 or a==2:
       print(f"{a} is prime no.")
       break
   if (a%i)== 0:
       print(f"{a} is not a prime no.")
       break
   else:
       print(f"{a} is a prime no.")
       break