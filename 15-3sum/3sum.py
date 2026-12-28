class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        l = set()
        for i in range(len(nums)):
            myset = set()
            for j in range(i + 1, len(nums)):
                a = -(nums[i] + nums[j])
                if a in myset:
                    temp = [nums[i], nums[j], a]
                    temp.sort()
                    l.add(tuple(temp))
                myset.add(nums[j])
        return [list(ans) for ans in l]