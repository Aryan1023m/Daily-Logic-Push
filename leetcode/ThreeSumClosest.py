def threeSumClosest(nums,target):
    nums.sort()
    closest=nums[0]+nums[1]+nums[2]
    for i in range(len(nums)-2):
        left=i+1
        right=len(nums)-1
    
        while left<right:
            add=nums[i]+nums[left]+nums[right]
            if abs(add-target)<abs(closest-target):
                closest=add
            if add==target:
                return add
            elif add<target:
                left+=1
            else:
                right-=1
    return closest
           

t=int(input())
for _ in range(t):
    nums=list(map(int, input().split()))
    target=int(input())
    print(threeSumClosest(nums,target))
