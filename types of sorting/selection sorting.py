num=[5,7,8,4,1,2,6,9,3]
def sort(num):
    n=len(num)
    for i in range(0,n):
        index=i
        for j in range(i+1,n):
            if num[j]<num[index]:
                index=j
        num[i],num[index]=num[index],num[i]
    print(num)
sort(num)