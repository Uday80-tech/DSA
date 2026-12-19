class Solution(object):
    def generate(self, numRows):
        result= []
        for n in range(1,numRows + 1):
            ans = [1]
            cal = 1
            for i in range(1,n):
                cal = cal * (n-i)
                cal = cal / i
                ans.append(cal)
            result.append(ans)
        return result

        