def totalMarkofStudent(rows,cols,matrix,i,j):
    if not (0<=i<rows and 0<=j<cols):
        return "Invalid Input."
    internal=matrix[i][0]
    external=matrix[i][1]
    return internal+external

t=int(input())
for _ in range(t):
    rows,cols=map(int,input().split())
    matrix=[list(map(int,input().split()))for _ in range(rows)]
    i,j=map(int,input().split())
    print(totalMarkofStudent(rows,cols,matrix,i,j))