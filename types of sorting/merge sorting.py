num=[4,1,3,9,7]
# sort this list
def merge_array(left,right):
    result=[]
    i,j=0,0
    n,m=len(left),len(right)
    while i<n and j<m:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    if i<n:
        while i<n:
            result.append(left[i])
            i+=1
    elif j<m:
        while j<m:
            result.append(right[j])
            j+=1
    return result
def f(num):
    if len(num)<=1:
        return num
    a=len(num)//2
    x=num[:a]
    y=num[a:]
    left=f(x)
    right=f(y)
    return merge_array(left,right)
print(f(num))
# TC=O(nlogn)
# SC=O(n)
