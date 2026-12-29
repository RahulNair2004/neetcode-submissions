class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        # 2d array for prefixSum
        self.prefixSum = [[0] * len(matrix[0]) for _ in range(len(matrix))]
        
        # For each row iteration if col == 0 then take only that col first one
        for row in range(len(matrix)):
            self.prefixSum[row][0] = matrix[row][0]
            # now for each column from 1 to len matrix we will add selfprefixSum with matrix
            for col in range(1,len(matrix[0])):
                self.prefixSum[row][col] = self.prefixSum[row][col -1] + matrix[row][col]
        # therefore if row is [3,5,2,7] = [3,8,10,15]
    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
               res = 0
               for row in range(row1,row2 +1):
                # iterate each row
                if col1>0:
                    # if col1 > 0 then sub the prefixSum and store in res
                    res += self.prefixSum[row][col2] - self.prefixSum[row][col1-1]
                else:
                    # if col1 == 0 just take col2
                    res += self.prefixSum[row][col2]
               return res


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)