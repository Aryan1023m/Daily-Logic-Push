def removeDuplicate(n:int,arr:list)->list:
    seen=set()
    result=[]
    if n != len(arr):
        return "Invalid Input"
    for num in arr:
        if num not in seen:
            seen.add(num)
            result.append(num)
    reverse=result[::-1]
    return reverse
t=int(input())
for _ in range(t):
    n=int(input())
    arr=list(map(int, input().split()))
    print(*removeDuplicate(n,arr))