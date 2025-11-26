
def merged(left,right):
    merge=[]
    #i=left,j=right
    i=j=0
    while i<len(left) and j<len(right):
        if(left[i]<right[j]):
            merge.append(left[i]) #append is automatically adds the result array address
            i=i+1
        else:
            merge.append(right[j])
            j=j+1
    while(i<len(left)):
        merge.append(left[i])
        i=i+1
    while(j<len(right)):
        merge.append(right[j])
        j=j+1  
    return merge 

left=[1,4,5,8]
right=[8,9,6,4,3,2]
print(merged(left,right))