class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minprices=prices[0]
        maxs=0
        for i in range(0,len(prices)):
            minprices=min(minprices,prices[i])
            maxs=max(maxs,prices[i]-minprices)
        return maxs