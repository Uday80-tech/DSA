class Solution(object):
    def maxSubArray(self, nums):
        maxi = float('-inf')
        sum = 0
        for i in nums:
            sum = sum + i
            maxi = max(maxi , sum)
            if sum < 0:
                sum = 0
        
        return maxi

        
        