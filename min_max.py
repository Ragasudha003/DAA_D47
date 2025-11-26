
def min_max(arr):
    if(len(arr)==1):
        return arr[0],arr[0]
    m=len(arr)//2
    left=arr[:m]
    right=arr[m:]
    l_min,l_max=min_max(left)
    r_min,r_max=min_max(right)

    return (min(l_min,r_min),max(l_max,r_max))

arr=[1,2,3,4,5,6,7,8,9]
print(min_max(arr))