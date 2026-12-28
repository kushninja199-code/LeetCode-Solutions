class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        n=len(nums)
        low=0
        high=n-1
        mid=int((high+low)/2)
        if target==nums[mid]:
            return mid
        else:
            while target!=nums[mid]:
                mid=int((high+low)/2)
                if nums[mid]==target and low<=high:
                    return mid
                    break
                elif high<low:
                    return -1
                    break
                elif nums[mid]>target:
                    high=mid-1
                elif nums[mid]<target:
                    low=mid+1