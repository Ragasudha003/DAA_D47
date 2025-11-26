
def binarysearch(arr,l,r,key):
    mid=(l+r)//2
    if(r>=1):
        if(key==arr[mid]):
            return mid
        elif(key<arr[mid]):
            return binarysearch(arr,l,mid-1,key)
        else:
            return binarysearch(arr,mid+1,r,key)
    else:
        return-1
    
arr=[1,2,3,5,6,9,11,16]
key=11
l=0
r=len(arr)-1
print(binarysearch(arr,l,r,key))



