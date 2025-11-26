# sum of n numbers using the iterative
def sum(n):
    res=0
    for i in range(n):
       res=n+res
    return res
    
n=3
res=sum(n)
print(res)
