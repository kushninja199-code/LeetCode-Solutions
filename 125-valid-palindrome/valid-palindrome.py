class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        x=""
        for ch in s:
            if ch.isalnum():
                x+=ch.lower()
        return x==x[::-1]