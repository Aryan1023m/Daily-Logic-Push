def findPivot(n:int, nums:list)->int:
    pivot=nums[n-1]
    i=0
    for j in range(len(nums)-1):
        if nums[j]<pivot:
            nums[i],nums[j]=nums[j],nums[i]
            i+=1
    nums[i],nums[n-1]=nums[n-1],nums[i]
    return i

t=int(input())
for _ in range(t):
    n=int(input())
    nums=list(map(int, input().split()))
    print(findPivot(n, nums))