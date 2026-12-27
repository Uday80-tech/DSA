class Solution(object):
    def maxProduct(self, nums):
        maxi = mini = ans = nums[0]


        for num in nums[1:]:
            if num < 0:
                mini ,maxi = maxi ,mini

            mini = min(num , mini * num)
            maxi = max(num , maxi * num)

            ans = max(ans ,maxi)

        return ans

        