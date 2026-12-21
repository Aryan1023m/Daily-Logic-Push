def numOfRotation(n,nums,k):
    # minimum=min(nums)
    # index=nums.index(minimum)
    # nums.sort()
    # or_index=-1
    # for i in range(len(nums)):
    #     if nums[i]==k:
    #         or_index=i
    #         break
    # return index, or_index

    left=0
    right=n-1
    rotation=0
    while left<right:
        mid=left+(right-left)//2

        if nums[mid]>nums[right]:
            left=mid+1
        else:
            mid=right
    rotation=left

    left=0
    right=n-1
    while left<=right:
        mid=left+(right-left)//2
        actual_mid=(rotation+mid)%2
        if nums[actual_mid]==k:
            return rotation, mid
        elif nums[actual_mid]<k:
            left=mid+1
        else:
            right=mid-1
    return rotation,-1

t=int(input())
for _ in range(t):
    n=int(input())
    nums=list(map(int, input().split()))
    k=int(input())
    print(*numOfRotation(n,nums,k),sep="\n")