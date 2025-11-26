def bucket_sort(arr):
    if len(arr) == 0:
        return arr

    min_val, max_val = min(arr), max(arr)  #finding the range
    bucket_count = len(arr)

   
    buckets = [[] for _ in range(bucket_count)] #creating mt bucket

   
    for num in arr:
        index = (num - min_val) * (bucket_count - 1) // (max_val - min_val) #distrubuting the elements
        buckets[index].append(num)

   
    sorted_arr = []
    for bucket in buckets:
        sorted_arr.extend(sorted(bucket)) #sorting and merging

    return sorted_arr


arr = [42, 32, 23, 52, 25, 47, 51, 12, 67]
# print(arr)
print("Sorted array:", bucket_sort(arr))
