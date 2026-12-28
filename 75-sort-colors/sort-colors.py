class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        if len(nums)==0:
            return None
        def f(num):
            n=len(num)
            count=0
            for i in range(0,n-1):
                if num[i]>num[i+1]:
                    num[i],num[i+1]=num[i+1],num[i]
                    count=1
            if count==0:
                return
            return f(num)
        f(nums)
        return nums