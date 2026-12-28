class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        length = 0
        i = len(s) - 1
        
        # Step 1: Skip all trailing spaces at the end
        while i >= 0 and s[i] == ' ':
            i -= 1
            
        # Step 2: Count characters until hitting another space
        while i >= 0 and s[i] != ' ':
            length += 1
            i -= 1
            
        return length