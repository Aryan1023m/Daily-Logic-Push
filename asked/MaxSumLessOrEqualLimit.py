def maxProductSubarray(nums):
    # max_prod=float("-inf")
    # left=0
    # while left<len(nums):
    #     curr_prod=1
    #     for right in range(left,len(nums)):
    #         curr_prod*=nums[right]
    #         max_prod=max(curr_prod,max_prod)
    #     left+=1
    # return max_prod

    res=max(nums)
    curr_max=1
    curr_min=1
    for num in nums:
        temp=num*curr_max
        curr_max=max(num,curr_max*num,curr_min*num)
        curr_min=min(temp,curr_min*num,num)
        res=max(res,curr_max)
    return res

nums=list(map(int, input().split()))
print(maxProductSubarray(nums))