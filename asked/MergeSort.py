# [38, 27, 43, 3]
def merge_sort(nums):
    if len(nums)<=1:
        return nums
    mid=len(nums)//2
    left=merge_sort(nums[:mid])
    right=merge_sort(nums[mid:])

    return merge(left, right)

def merge(left, right):
    i=0
    j=0
    sorted_arr=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            sorted_arr.append(left[i])
            i+=1
        else:
            sorted_arr.append(right[j])
            j+=1
    sorted_arr.extend(left[i:])
    sorted_arr.extend(right[j:])
    return sorted_arr

t=int(input())
for _ in range(t):
    nums=list(map(int,input().split()))
    print(merge_sort(nums))
