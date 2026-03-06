print("program 1")
print()
for i in range(0,6):
   for j in range(0,i):
       print("*",end="")
   print("")

print()
print("program 2")
print()
n=5
for i in range(n,0,-1):
   for j in range(0,i):
       print("*",end="")
   print("")

print()
print("program 3")
print()
n=5
for i in range(0,n):
   for j in range(n-i):
       print(" ",end="")
   for k in range(1,2*i):
       print("*",end="")
   print("")

print()
print("program 4")
print()
n=5
for i in range(n,0,-1):
   for j in range(n-i):
       print(" ",end="")
   for k in range(1,2*i):
       print("*",end="")
   print("")

print()
print("program 5")
print()
n=5
for i in range(0,n):
   for j in range(n-i):
       print(" ",end="")
   for k in range(1,2*i):
       print("*",end="")
   print("")
for i in range(n,0,-1):
   for j in range(n-i):
       print(" ",end="")
   for k in range(1,2*i):
       print("*",end="")
   print("")

print()
print("program 6")
print()

n=5
for i in range(1,n+1):
   for j in range(1,n+1):
       if i==1 or i==n or j==1 or j==n:
           print("*",end="")
       else:
           print(" ",end="")
   print()
