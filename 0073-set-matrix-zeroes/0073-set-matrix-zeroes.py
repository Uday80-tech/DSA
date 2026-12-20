class Solution(object):
    def setZeroes(self, matrix):
        r = len(matrix)
        c = len(matrix[0])
        row = False
        column = False

        for i in range(r):                #checking row signs
            if matrix[i][0] == 0:
                row = True
                break
        
        for i in range(c):                # cheking column signs
            if matrix[0][i] == 0:
                column = True
                break

        for i in range(r):
            for j in range(c):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0  # marking row
                    matrix[0][j] = 0 #marking column

        for i in range(1,r):
            for j in range(1,c):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0


        if row:
            for i in range(r):
                matrix[i][0] = 0

        if column:
            for i in range(c):
                matrix[0][i] = 0

              