t=int(input())
for _ in range(t):
    n=int(input())
    nums=list(map(int, input().split()))
    target=int(input())
    hashmap={}
    ans=None
    for i,v in enumerate(nums):
        complement=target-nums[i]
        if complement in hashmap:
            ans=[hashmap[complement],i]
            break
        hashmap[v]=i
    print(ans)


