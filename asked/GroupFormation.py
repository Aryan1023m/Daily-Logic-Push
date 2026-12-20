def groupFormation(n, arr, t):
    if n <= 0 or len(arr) != n or not 1 <= t <= n:
        return "Invalid Input"
    arr.sort()
    max_diff=0
    curr_diff=0
    for i in range(0,n-t+1,t):
        minimum=arr[i]
        maximum=arr[i+t-1]
        curr_diff=maximum-minimum
        max_diff=max(curr_diff,max_diff)
    return max_diff

tst_case=int(input())
for _ in range(tst_case):
    n=int(input())
    arr=list(map(int, input().split()))
    t=int(input())
   

    print(groupFormation(n,arr,t))