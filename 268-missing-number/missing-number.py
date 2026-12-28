class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a=max(nums)
        b=min(nums)
        for i in range(0,a):
            if i not in nums:
                return i
        return a+1