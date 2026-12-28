class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        a=[]
        max_candies=max(candies)
        for i in candies:
            if i+extraCandies>=max_candies:
                a.append(True)
            else:
                a.append(False)
        return a