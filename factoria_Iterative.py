# iterative
def fact(n):
    res=1
    for i in range(2,n+1):
        res=res*i
    return res

n=2
result=fact(n)
print(result)