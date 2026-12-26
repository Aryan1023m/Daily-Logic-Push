def oldPriceAnalysis(n,arr):
    # old_num=[]
    # count=0
    # total=0
    # for i in range(len(arr)):
    #     if arr[i]%2!=0:
    #         old_num.append(arr[i])
    #         count+=1
    # total=sum(old_num)
    # avg=total/2
    # return total,count,f"{avg:.2f}"

    # without extra-space

    odd_sum=0
    count=0
    for i in range(n):
        if arr[i]%2!=0:
            odd_sum+=arr[i]
            count+=1
    average=odd_sum/2
    return odd_sum,count,f"{average:.2f}"

t=int(input())
for _ in range(t):
    n=int(input())
    arr=list(map(int, input().split()))

    print(*oldPriceAnalysis(n,arr))