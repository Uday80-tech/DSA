class Solution(object):
    def setZeroes(self, matrix):
        r = len(matrix)
        c = len(matrix[0])
        row = [0]*r
        column = [0]*c 
        for i in range(r):
            for j in range(c):
                if matrix[i][j] == 0:
                    row[i] = 1
                    column[j] = 1

        for i in range(r):
            for j in range(c):
                if row[i] == 1 or column[j] == 1:
                    matrix[i][j] = 0

              