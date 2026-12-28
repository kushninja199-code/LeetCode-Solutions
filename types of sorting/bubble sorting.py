num=[5,7,8,4,1,2,6,9,3]
# sort this list.
def f(num):
    n=len(num)
    count=0
    for i in range(0,n-1):
        if num[i]>num[i+1]:
            num[i],num[i+1]=num[i+1],num[i]
            count=1
    if count==0:
        return
    return f(num)
f(num)
print(num)
