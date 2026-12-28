nums=[2,4,67,-4,78]
target=4
count=0
for i in range(len(nums)):
    if nums[i] == target:
        print(i) 
        count=1
if count==0:
    print(-1)  
