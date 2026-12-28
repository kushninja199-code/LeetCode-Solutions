class Solution(object):
    def countDigits(self, num):
        """
        :type num: int
        :rtype: int
        """
        a=[]
        num=str(num)
        for i in num:
            b=int(i)
            num=int(num)
            if num%b==0:
                a.append(b)
            else:
                continue
        return len(a)