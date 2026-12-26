def merge_sort(nums):
    if len(nums)<=1:
        return nums,0
    mid=len(nums)//2
    left,left_count=merge_sort(nums[:mid])
    right,right_count=merge_sort(nums[mid:])

    sorted_arr, merge_count=merge(left,right)
    return sorted_arr, left_count+right_count+merge_count

def merge(left, right):
    i=j=0
    count=0
    sorted_arr=[]
    while i<len(left) and j<len(right):
        if left[i]<=right[j]:
            sorted_arr.append(left[i])
            i+=1
        else:
            sorted_arr.append(right[j])
            count+=len(left)-i
            j+=1
    sorted_arr.extend(left[i:])
    sorted_arr.extend(right[j:])

    return sorted_arr, count

def minSwaps(s,x):
    if sorted(s)!=sorted(x):
        return -1
    mappings={}
    for i in range(len(x)):
        mappings[x[i]]=i
    nums=[mappings[num] for num in s]
    sorted_arr,count=merge_sort(nums)
    return count

t=int(input())
for _ in range(t):
    s=list(map(int, input().split(",")))
    x=list(map(int, input().split(",")))
    print(minSwaps(s,x))