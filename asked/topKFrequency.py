def topKFrequency(nums,k):
    hashmap={}
    result=[]
    for num in nums:
        hashmap[num]=hashmap.get(num,0)+1
    sorted_hashmap=sorted(hashmap.items(),key=lambda x:x[1], reverse=True)
    for i in range(k):
        result.append(sorted_hashmap[i][0])
    return result 

t=int(input())
for _ in range(t):
    nums=list(map(int, input().split()))
    k=int(input())
    print(topKFrequency(nums,k))

#17 38 17 38 3 12 4 38