ss="siva"
a=len(ss)
def rec(s):
   if len(s)<=1:
       return s
   else:
       return rec(s[1:])+s[0]
rec(ss)