# easy
nums = [2,7,11,15], target = 9
for i in range(0,len(nums)):
    if target-nums[i] in nums:
        return  [nums.index(target-nums[i]),i]
