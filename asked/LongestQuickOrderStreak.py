def longestContiguousSubarray(n,arr,t):
    max_len=0
    curr_len=0
    first_value=0
    last_index=0
    curr_idx=0
    for i in range(n):
        if arr[i]<=t:
            if curr_len==0:
                curr_idx=i
            curr_len+=1
            if curr_len>max_len:
                max_len=curr_len
                first_value=arr[curr_idx]
                last_index=i
        else:
            curr_len=0
    return first_value, max_len, last_index
t=int(input())
for _ in range(t):
    n=int(input())
    arr=list(map(int,input().split()))
    t=int(input())
    print(*longestContiguousSubarray(n,arr,t))
