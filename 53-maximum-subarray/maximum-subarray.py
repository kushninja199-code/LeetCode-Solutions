class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        maxsum=float("-inf")
        s=0
        for i in range(0,len(nums)):
            s+=nums[i]
            maxsum=max(maxsum,s)
            if s<0:
                s=0
        return maxsum            