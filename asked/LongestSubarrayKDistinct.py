def longestSubarrayKDistinct(arr:list, n:int, k:int)->int:
    freq={}
    max_len=0
    left=0
    for right in range(len(arr)):
        right_num=arr[right]
        freq[right_num]=freq.get(right_num,0)+1

        while len(freq)>k:
            left_num=arr[left]
            freq[left_num]-=1
            if freq[left_num]==0:
                del freq[left_num]
            left+=1
        max_len=max(max_len,right-left+1)
    return max_len

n,k=map(int,input().split())
arr=list(map(int, input().split()))
print(longestSubarrayKDistinct(arr,n,k))