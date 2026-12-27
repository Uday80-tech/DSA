class Solution(object):
    def maxProduct(self, nums):
        ans = nums[0]
        prod = 1

        for i in range(len(nums)):
            if prod == 0:
                prod = 1
            prod = prod * nums[i]
            ans = max (ans , prod)

        prod = 1
        for i in range(len(nums)-1,-1,-1):
            if prod == 0:
                prod = 1
            prod = prod * nums[i]
            ans = max (ans , prod)
        return ans
        