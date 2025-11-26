
def sm(n,arr):
    color_count={} #empty dictionary
    for sock in arr: #sock=sock
        if sock in color_count:
            color_count[sock] += 1 
            
        else:
            color_count[sock]=1 
    pair=0
    for count in color_count.values():
        pair +=count//2
        
        
    return pair
    
n=9
arr=[1,1,1,1,2,2,2,3,5]

print (sm(n,arr))

