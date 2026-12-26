def chargeLaptop(n,arr):
    count=0
    for i in range(len(arr)):
        if arr[i]>=5:
            count+=1
    return count
t=int(input())
for _ in range(t):
    n=int(input())
    arr=list(map(int,input().split()))
    print(chargeLaptop(n,arr))