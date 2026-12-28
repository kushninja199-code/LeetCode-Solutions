matrix = [[1,2,3],[4,5,6],[7,8,9]]
for i in range(0,len(matrix[0])):
    for j in range(i+1,len(matrix)):
        if i!=j:
            k=matrix[i][j]
            matrix[i][j]=matrix[j][i]
            matrix[j][i]=k
for i in range(0,len(matrix)):
    matrix[i].reverse()
print(matrix)