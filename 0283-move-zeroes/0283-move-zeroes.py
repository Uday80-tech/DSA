class Solution(object):
    def moveZeroes(self, nums):
        n = len(nums)
        for i in range(0,n):
            swap = False
            for j in range(0 ,n-i-1):

                if nums[j] == 0:
                    nums[j] , nums[j+1] = nums[j+1] ,nums[j]
                    swap =  True

            if not swap:
                break
        return nums
        