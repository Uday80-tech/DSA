class Solution(object):
    def largestOddNumber(self, num):
        return num.rstrip("02468")

        n = int(num)
        while n > 0:
            if n% 2 != 0:
                return str(n)
            n = n // 10
        
        return ""


        