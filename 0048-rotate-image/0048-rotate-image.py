class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        for i in range(len(matrix)):
            for j in range(i+1,len(matrix[0])):
                if i!=j:
                    matrix[i][j],matrix[j][i]=matrix[j][i],matrix[i][j]
        
        for row in matrix:
            left=0
            right=len(row)-1

            while left<right:
                row[left],row[right]=row[right],row[left]
                left+=1
                right-=1
        