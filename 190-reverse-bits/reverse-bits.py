class Solution(object):
    def reverseBits(self, n):
        """
        :type n: int
        :rtype: int
        """
        a=bin(n)[2:].zfill(32)
        a=a[::-1]
        b=int(a,2)
        return b