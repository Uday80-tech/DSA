class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        total = 0
        n = len(nums)
        for i in range(n):
            total = total + nums[i]

        return (n*(n+1))/2 - total

        