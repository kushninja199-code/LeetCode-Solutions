class Solution(object):
    def hammingWeight(self, n):
        count=0
        while not(n==0):
            n=n&(n-1)
            count=count+1
        return count