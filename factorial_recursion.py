# factorial using recur
def fact(n):
     if (n==0):
         return 1 #return 0 for sum,return 1 for multi
     else:
      return (n*fact(n-1)) #for n sum we need the + instead of *
    
n=5
res=fact(n)
print(res) 