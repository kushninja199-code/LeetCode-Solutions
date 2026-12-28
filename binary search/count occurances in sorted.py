arr= [1, 1, 2, 2, 2, 2, 3]
target = 2
count=0
for i in range(0,len(arr)):
    if arr[i]==target:
        count+=1
print(count)