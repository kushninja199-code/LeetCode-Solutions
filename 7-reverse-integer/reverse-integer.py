class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """

        INT_MIN, INT_MAX = -(2**31), 2**31 - 1
        sign = -1 if x < 0 else 1
        num = abs(x)
        rev = 0

        while num != 0:
            digit = num % 10
            num //= 10
            if rev > INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                return 0
            rev = rev * 10 + digit

        res = sign * rev
        return res if INT_MIN <= res <= INT_MAX else 0
