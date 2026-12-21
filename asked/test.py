arr=[1,2,3]
matrix=[[0,2,3],[1,0,3],[1,2,0]]
# /print(*matrix, sep="\n")
row_sum=0
result=[]
for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if i==j:
            matrix[i][j]=arr[i]
    row_sum+=sum(matrix[i])
    result.append(row_sum)
print(result)