class Solution(object):
    def getRow(self, n):
        ans = [1]
        cal = 1
        for i in range(1,n + 1):
            cal = cal * (n+1-i)
            cal = cal / i
            ans.append(cal)
        return ans
        