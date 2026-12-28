nums = [2,7,11,15], target = 9
a=set()
for i in range(0,len(nums)):
    for j in range(0,len(nums)):
        if (nums[i]+nums[j])==target:
            a.add(i)
            a.add(j)
print(list(a))

# or

