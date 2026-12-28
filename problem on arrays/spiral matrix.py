matrix = [[1,2,3],[4,5,6],[7,8,9]]
f=[]
n=len(matrix)
top=0
bottom=n-1
m=len(matrix[0])
right=m-1
left=0
while top<=bottom and left<=right:
    for i in range(left,right+1):
        f.append(matrix[top][i])
    top+=1
    for j in range(top,bottom+1):
        f.append(matrix[j][right])
    right-=1
    if top<=bottom:
        for i in range(right,left-1,-1):
            f.append(matrix[bottom][i])
        bottom-=1
    if left<=right:
        for i in range(bottom,top-1,-1):
            f.append(matrix[i][left])
        left+=1
print(f)