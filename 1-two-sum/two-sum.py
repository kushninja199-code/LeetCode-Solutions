class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        # Dictionary to store the number as key and its index as value
        seen = {}
        
        # Iterate through the list with both index and value
        for i, num in enumerate(nums):
            complement = target - num
            
            # Check if the complement is already in the dictionary
            if complement in seen:
                return [seen[complement], i]
                
            # Store the current number and its index
            seen[num] = i
            
        return []