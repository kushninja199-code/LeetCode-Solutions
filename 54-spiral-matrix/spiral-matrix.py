class Solution(object):
    def spiralOrder(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: List[int]
        """
        if not matrix:
            return []
            
        f = []
        n = len(matrix)
        m = len(matrix[0])
        
        top, bottom = 0, n - 1
        left, right = 0, m - 1
        
        while top <= bottom and left <= right:
            for i in range(left, right + 1):
                f.append(matrix[top][i])
            top += 1
            
            for j in range(top, bottom + 1):
                f.append(matrix[j][right])
            right -= 1
            
            if top <= bottom:
                for i in range(right, left - 1, -1):
                    f.append(matrix[bottom][i])
                bottom -= 1
                
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    f.append(matrix[i][left])
                left += 1
                
        return f
