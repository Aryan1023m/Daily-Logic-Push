def maxSubarraySum(arr):
    max_sum=float('-inf')
    curr_sum=0
    first_index=0
    last_index=0
    temp_start=0
    for i in range(len(arr)):
        if curr_sum<0:
            curr_sum=0
            temp_start=i
        curr_sum+=arr[i]
        if curr_sum>max_sum:
            max_sum=curr_sum
            first_index=temp_start
            last_index=i
    max_subarray_element=arr[first_index:last_index+1]
    return max_sum, *max_subarray_element
t=int(input())
for _ in range(t):
    arr=list(map(int, input().split()))
    print(*maxSubarraySum(arr))
