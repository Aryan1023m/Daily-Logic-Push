def firstNlastOcc(n,nums, target, isFirst):
    left=0
    right=n-1
    ans=0

    while left<=right:
        mid=left+(right-left)//2
        if nums[mid]==target:
            ans=mid
            if isFirst:
                right=mid-1
            else:
                left=mid+1
        elif nums[mid]<target:
            left=mid+1
        else:
            right=mid-1
    return ans
def checkOccurrence(n,nums, target):
    first=firstNlastOcc(n,nums, target, True)
    last=firstNlastOcc(n,target,False)

    if first==-1:
        return -1,-1, 0
    frequency=abs(first-last)
    return first,last,frequency

t=int(input())
for _ in range(t):
    n=int(input())
    nums=list(map(int, input().split(",")))
    target=int(input())
    print(checkOccurrence(n,nums,target))


#8
#1 2 2 2 3 4 5 5
#2


