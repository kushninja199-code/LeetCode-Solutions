nums = [-1, 0, 1, 2, -1, -4]
l = set()

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        myset=set()
        a = -(nums[i] + nums[j])
        if a in myset:
            temp = [nums[i], nums[j], a]
            temp.sort()
            l.add(tuple(temp))
        myset.add(nums[j])

print([list(ans) for ans in l])