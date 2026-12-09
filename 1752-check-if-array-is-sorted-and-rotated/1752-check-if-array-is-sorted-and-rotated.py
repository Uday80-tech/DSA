class Solution(object):
    def check(self, nums):
        n = len(nums)
        count = 0

        for i in range(0,n-1):
            
            if nums[i] > nums[i + 1]:
                count += 1

        if nums[n-1]>nums[0]:
            count += 1

        return count <= 1  

        