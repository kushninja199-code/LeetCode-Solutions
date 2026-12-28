class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        a=1
        b=0
        n=str(n)
        for i in n:
            c=int(i)
            a*=c
            b+=c
        return a-b