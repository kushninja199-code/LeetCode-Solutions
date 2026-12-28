class Solution(object):
    def searchMatrix(self, matrix, target):
        """
        :type matrix: List[List[int]]
        :type target: int
        :rtype: bool
        """
        min=0
        max=len(matrix[0])*len(matrix)
        while(max>min):
            mid=(max+min)//2
            if(target==matrix[mid//len(matrix[0])][mid%len(matrix[0])]):
                return True
            elif matrix[mid//len(matrix[0])][mid%len(matrix[0])]>target:
                max=mid
            elif matrix[mid//len(matrix[0])][mid%len(matrix[0])]<target:
                min=mid+1
        return False
                