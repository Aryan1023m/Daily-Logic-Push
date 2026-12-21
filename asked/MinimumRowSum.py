def minimumRowSum(n,cost,matrix):
    row_sum=0
    result=[]
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if i==j:
                matrix[i][j]=cost[i]
        row_sum+=sum(matrix[i])
        result.append(row_sum)
    return min(result)
t=int(input())
for _ in range(t):
    n=int(input())
    cost=list(map(int, input().strip().split()))
    matrix=[list(map(int, input().split())) for _ in range(n)]
    print(minimumRowSum(n,cost,matrix))

