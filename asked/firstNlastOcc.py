def firstAndLastOcc(n,nums,x,isfirst):
    left=0
    right=n-1

    while left<=right:
        mid=left+(right-left)//2
        if nums[mid]==x:
            ans=mid
            if isfirst:
                right=mid-1
            else:
                left=mid+1
        elif nums[mid]<x:
            left=mid+1
        else:
            right=mid-1
    return ans

def checkOcc(n,nums,x):
    first=firstAndLastOcc(n,nums,x,True)
    last=firstAndLastOcc(n,nums,x,False)

    if first==-1:
        return -1,-1,0
    total=abs(first-last)
    return first,last,total


t=int(input())
for _ in range(t):
    n=int(input())
    nums=list(map(int, input().split()))
    x=int(input())
    print(*checkOcc(n,nums,x))
