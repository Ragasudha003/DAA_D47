# its for the -ve and +ve powers using recursive function
def power(base,exponent):
     if(exponent==0):
         return 1
     else:
         return base*power(base,exponent-1)

base=2
exponent=-5
res=power(base,abs(exponent))
if(exponent<0):
   res=1/res
print(res)