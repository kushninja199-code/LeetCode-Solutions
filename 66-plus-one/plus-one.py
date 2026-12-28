class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        str_digits = ''.join(map(str, digits))
        num = int(str_digits) + 1
        num=str(num)
        output = [int(i) for i in str(num)]
        return output