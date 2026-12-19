def nLarnSmall(rank,n):
    if 1<n>10:
        return "Invalid Input."
    else:
        nSmallest=rank[n-1]
        nLargest=rank[10-n]
    return nSmallest,nLargest
         
t=int(input())
for _ in range(t):
    n=int(input())
    rank=[1,2,3,4,5,6,7,8,9,10]
    print(*nLarnSmall(rank,n))