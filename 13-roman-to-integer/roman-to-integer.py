class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        r = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
        total_sum = 0
        for char in s:
            total_sum += r[char]
        for i in range(0, len(s) - 1):
            if r[s[i]] < r[s[i+1]]:
                total_sum -= 2 * r[s[i]]
        return total_sum