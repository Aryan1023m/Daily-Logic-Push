t=int(input())
for _ in range(t):
    n=int(input())
    nums=list(map(int, input().split()))
    target=int(input())

    left=0
    right=len(nums)-1
    ans=None
    while left<right:
        add=nums[left]+nums[right]
        if add==target:
            ans=[left+1,right+1]
            break
        elif add<target:
            left+=1
        else:
            right-=1
    print(ans)