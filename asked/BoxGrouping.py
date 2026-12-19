def group_boxes(n,w,arr):

    curr_group=0
    group_count=0
    boxed_used=0
    for i in range(len(arr)):
        if arr[i] > w:
            break

        if curr_group+arr[i]<=w:
            curr_group+=arr[i]
        else:
            group_count+=1
            curr_group=arr[i]
        boxed_used+=1

    if curr_group>0:
        group_count+=1
    return group_count, boxed_used

t=int(input())
for _ in range(t):
    n,w=map(int,input().split())
    arr=list(map(int, input().split()))
    print(*group_boxes(n,w,arr))
