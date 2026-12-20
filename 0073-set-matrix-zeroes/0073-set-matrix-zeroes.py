class Solution(object):
    def setZeroes(self, matrix):
        r = len(matrix)
        c = len(matrix[0])
        res = [[1 for _ in range(c)] for _ in range(r)]  
        for i in range(r):
            for j in range(c):
                if matrix[i][j] == 0:
                    for k in range(r):
                        res[k][j] = 0

                    for k in range(c):
                        res[i][k] = 0
        for i in range(r):
            for j in range(c):
                if res[i][j] == 0:
                    matrix[i][j] = 0

              