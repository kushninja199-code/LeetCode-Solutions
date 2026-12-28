class Solution(object):
    def rearrangeArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        positivenum=0
        negativenum=1
        result=[0]*len(nums)
        for i in range(0,len(nums)):
            if nums[i]>0:
                result[positivenum]=nums[i]
                positivenum+=2
            elif nums[i]<0:
                result[negativenum]=nums[i]
                negativenum+=2
        return result