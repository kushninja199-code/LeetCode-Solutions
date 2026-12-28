class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""
        
        # Sort the array lexicographically (alphabetically)
        strs.sort()
        
        first = strs[0]
        last = strs[-1]
        i = 0
        
        # Compare characters between the first and last string
        while i < len(first) and i < len(last) and first[i] == last[i]:
            i += 1
            
        # The common slice is the longest common prefix
        return first[:i]
            