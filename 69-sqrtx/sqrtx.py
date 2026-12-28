class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """

        if x < 2:
            return x

        left, right = 1, x // 2
        ans = 1

        while left <= right:
            mid = left + (right - left) // 2
            if mid * mid == x:
                return mid
            elif mid * mid < x:
                ans = mid        # mid is a valid floor candidate
                left = mid + 1   # try to find a larger valid value
            else:
                right = mid - 1  # mid^2 is too large

        return ans


