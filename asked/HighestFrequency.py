def highestFrequency(n:int,nums:list)->int:
    hashmap={}
    max_freq=0
    ans=float('inf')
    for num in nums:
        hashmap[num]=hashmap.get(num,0)+1
    for i, v in hashmap.items():
        if v>max_freq:
            max_freq=v
            ans=i
        elif v==max_freq and i<ans:
            ans=i
    return ans
t=int(input())
for _ in range(t):
    n=int(input())
    nums=list(map(int, input().split()))
    print(highestFrequency(n,nums))