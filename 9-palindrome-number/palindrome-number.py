class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        n=x
        if x==0:
            return True
        elif x>0:
            result=0
            while n>0:
                rd=n%10
                result=(result*10)+rd
                n=n//10
            if result==x:
                return True
            else:
                return False
        else:
            return False
